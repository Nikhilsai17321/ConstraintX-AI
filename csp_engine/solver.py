from copy import deepcopy
from time import perf_counter

class CSP:
    """Binary-constraint CSP. constraint(a, va, b, vb) returns True when compatible."""
    def __init__(self, variables, domains, neighbors, constraint):
        self.variables = list(variables)
        self.domains = {v: list(domains[v]) for v in self.variables}
        self.neighbors = {v: list(neighbors.get(v, [])) for v in self.variables}
        self.constraint = constraint
        for v in self.variables:
            if not self.domains[v]:
                raise ValueError(f"Variable {v!r} has an empty domain.")
            for n in self.neighbors[v]:
                if n not in self.variables:
                    raise ValueError(f"Unknown neighbor {n!r} for variable {v!r}.")

def solve_csp(csp, mrv=True, degree=True, lcv=True):
    start = perf_counter()
    trace = []
    stats = {"nodes": 0, "backtracks": 0, "deletions": 0}

    def compatible(var, value, assignment):
        return all(csp.constraint(var, value, other, other_value)
                   for other, other_value in assignment.items()
                   if other in csp.neighbors[var])

    def choose_var(assignment, domains):
        unassigned = [v for v in csp.variables if v not in assignment]
        if not mrv:
            return unassigned[0]
        # MRV, then degree (most unassigned neighbors).
        return min(unassigned, key=lambda v: (
            len(domains[v]),
            -sum(1 for n in csp.neighbors[v] if n not in assignment) if degree else 0,
            csp.variables.index(v)
        ))

    def ordered_values(var, domains, assignment):
        values = list(domains[var])
        if not lcv:
            return values
        def impact(value):
            removed = 0
            for neighbor in csp.neighbors[var]:
                if neighbor not in assignment:
                    removed += sum(not csp.constraint(var, value, neighbor, nv)
                                   for nv in domains[neighbor])
            return removed
        return sorted(values, key=impact)

    def backtrack(assignment, domains):
        if len(assignment) == len(csp.variables):
            return assignment
        var = choose_var(assignment, domains)
        for value in ordered_values(var, domains, assignment):
            stats["nodes"] += 1
            if not compatible(var, value, assignment):
                continue
            new_assignment = dict(assignment)
            new_assignment[var] = value
            new_domains = deepcopy(domains)
            new_domains[var] = [value]
            failed = False
            for neighbor in csp.neighbors[var]:
                if neighbor in new_assignment:
                    continue
                before = list(new_domains[neighbor])
                new_domains[neighbor] = [
                    nv for nv in before
                    if csp.constraint(var, value, neighbor, nv)
                ]
                removed = len(before) - len(new_domains[neighbor])
                if removed:
                    stats["deletions"] += removed
                    trace.append(f"{var}={value}: removed {before!r} → {new_domains[neighbor]!r} from {neighbor}")
                if not new_domains[neighbor]:
                    trace.append(f"Domain wipeout: {neighbor} has no values; backtracking.")
                    failed = True
                    break
            if failed:
                stats["backtracks"] += 1
                continue
            answer = backtrack(new_assignment, new_domains)
            if answer is not None:
                return answer
            stats["backtracks"] += 1
            trace.append(f"Backtracking from {var}={value}.")
        return None

    solution = backtrack({}, deepcopy(csp.domains))
    return {
        "solution": solution,
        "nodes": stats["nodes"],
        "backtracks": stats["backtracks"],
        "deletions": stats["deletions"],
        "trace": trace,
        "elapsed": perf_counter() - start,
    }

from csp_engine import CSP

def map_coloring(colors):
    variables = ["A", "B", "C", "D", "E", "F"]
    edges = [("A","B"), ("A","C"), ("B","C"), ("B","D"),
             ("C","D"), ("C","E"), ("D","E"), ("D","F"), ("E","F")]
    neighbors = {v: [] for v in variables}
    for a, b in edges:
        neighbors[a].append(b)
        neighbors[b].append(a)
    return CSP(variables, {v: colors for v in variables}, neighbors,
               lambda a, va, b, vb: va != vb)

def n_queens(n):
    variables = [f"Q{i}" for i in range(n)]
    rows = list(range(n))
    neighbors = {v: [u for u in variables if u != v] for v in variables}
    def safe(a, ra, b, rb):
        ca, cb = int(a[1:]), int(b[1:])
        return ra != rb and abs(ra-rb) != abs(ca-cb)
    return CSP(variables, {v: rows for v in variables}, neighbors, safe)

def exam_scheduling(count, slots):
    variables = [f"Exam {i+1}" for i in range(count)]
    # Illustrative conflict graph: neighboring exams share students.
    edges = []
    for i in range(count):
        for j in range(i+1, count):
            if (i + j) % 3 != 0 or j == i + 1:
                edges.append((variables[i], variables[j]))
    neighbors = {v: [] for v in variables}
    for a, b in edges:
        neighbors[a].append(b)
        neighbors[b].append(a)
    return CSP(variables, {v: slots for v in variables}, neighbors,
               lambda a, va, b, vb: va != vb)

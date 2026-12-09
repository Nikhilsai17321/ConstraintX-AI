import unittest
from csp_engine import CSP, solve_csp

class SolverTests(unittest.TestCase):
    def test_forward_checking_finds_solution(self):
        variables = ["A", "B", "C"]
        domains = {v: ["red", "green", "blue"] for v in variables}
        neighbors = {"A": ["B","C"], "B": ["A","C"], "C": ["A","B"]}
        csp = CSP(variables, domains, neighbors, lambda a, x, b, y: x != y)
        result = solve_csp(csp)
        self.assertIsNotNone(result["solution"])
        self.assertEqual(len(set(result["solution"].values())), 3)
        self.assertGreater(result["deletions"], 0)

    def test_unsatisfiable(self):
        variables = ["A", "B", "C"]
        domains = {v: [1, 2] for v in variables}
        neighbors = {"A": ["B","C"], "B": ["A","C"], "C": ["A","B"]}
        csp = CSP(variables, domains, neighbors, lambda a, x, b, y: x != y)
        self.assertIsNone(solve_csp(csp)["solution"])

if __name__ == "__main__":
    unittest.main()

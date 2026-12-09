import streamlit as st
from csp_engine import CSP, solve_csp
from problems import map_coloring, n_queens, exam_scheduling

st.set_page_config(page_title="ConstraintX AI", page_icon="🧩", layout="wide")
st.title("🧩 ConstraintX AI")
st.caption("A general-purpose Constraint Satisfaction Problem (CSP) solver powered by Backtracking + Forward Checking.")

with st.sidebar:
    st.header("Problem")
    problem_name = st.selectbox("Choose a problem", ["Map Coloring", "N-Queens", "Exam Scheduling"])
    st.markdown("---")
    st.subheader("Solver settings")
    use_mrv = st.checkbox("MRV variable selection", value=True)
    use_degree = st.checkbox("Degree tie-breaker", value=True)
    use_lcv = st.checkbox("Least Constraining Value", value=True)

st.markdown("""
A CSP consists of **variables**, **domains** (allowed values), and **constraints**.
ConstraintX assigns values while checking constraints. After each assignment,
**Forward Checking** removes values that can no longer work from neighboring domains.
""")

if problem_name == "Map Coloring":
    st.subheader("Map-coloring demo")
    st.write("Assign a color to each region so neighboring regions never share a color.")
    colors = st.multiselect("Available colors", ["Red", "Green", "Blue", "Yellow"], default=["Red", "Green", "Blue"])
    if len(colors) < 2:
        st.warning("Choose at least two colors.")
        st.stop()
    csp = map_coloring(colors)
    description = "Regions: A, B, C, D, E, F. Adjacent regions must have different colors."
elif problem_name == "N-Queens":
    n = st.slider("Board size (N)", min_value=4, max_value=12, value=8)
    csp = n_queens(n)
    description = f"Place {n} queens on an {n}×{n} board so no two queens attack each other."
else:
    st.subheader("Exam scheduling demo")
    exam_count = st.slider("Number of exams", min_value=3, max_value=8, value=5)
    slots = st.multiselect("Available time slots", ["Mon 9 AM", "Mon 1 PM", "Tue 9 AM", "Tue 1 PM", "Wed 9 AM"], default=["Mon 9 AM", "Mon 1 PM", "Tue 9 AM", "Tue 1 PM"])
    if len(slots) == 0:
        st.warning("Select at least one time slot.")
        st.stop()
    csp = exam_scheduling(exam_count, slots)
    description = "Each exam gets one slot. Exams connected by a shared-student conflict cannot be scheduled together."

st.info(description)
if st.button("▶ Solve CSP", type="primary", use_container_width=True):
    result = solve_csp(csp, mrv=use_mrv, degree=use_degree, lcv=use_lcv)
    st.session_state["last_result"] = result
    st.session_state["last_problem"] = problem_name

result = st.session_state.get("last_result")
if result and st.session_state.get("last_problem") == problem_name:
    st.markdown("---")
    if result["solution"] is None:
        st.error("No solution found with the selected domains and constraints.")
    else:
        st.success("A valid solution was found.")
        left, right = st.columns([1, 1])
        with left:
            st.subheader("Assignment")
            st.subheader("Solution")

            header_variable, header_value = st.columns([1, 2])
            header_variable.markdown("**Variable**")
            header_value.markdown("**Assigned value**")

            for variable, value in result["solution"].items():
                variable_column, value_column = st.columns([1, 2])
                variable_column.text(str(variable))
                value_column.text(str(value))
        with right:
            st.subheader("Solver statistics")
            st.metric("Search nodes", result["nodes"])
            st.metric("Backtracks", result["backtracks"])
            st.metric("Forward-check deletions", result["deletions"])
            st.metric("Elapsed time", f'{result["elapsed"]:.4f} s')
        if problem_name == "N-Queens":
            n = len(result["solution"])
            board = [["⬜" if (r+c)%2 == 0 else "⬛" for c in range(n)] for r in range(n)]
            for col, row in result["solution"].items():
                board[row][int(col[1:])] = "♛"
            st.subheader("Board")
            st.code("\n".join(" ".join(row) for row in board))
        st.subheader("Forward-checking trace")
        if result["trace"]:
            st.code("\n".join(result["trace"][-250:]))
        else:
            st.write("No domain reductions were needed.")
    with st.expander("How the solver works"):
        st.markdown("""
1. Select an unassigned variable (MRV chooses the smallest remaining domain).
2. Try a value (LCV tries the value that rules out the fewest neighbor values).
3. Check the constraints against existing assignments.
4. Run Forward Checking: remove incompatible values from unassigned neighbors.
5. If a domain becomes empty, backtrack and try another value.
6. Continue until every variable is assigned or all choices fail.
""")

st.markdown("---")
st.caption("ConstraintX AI • Educational CSP agent • No external AI API required")


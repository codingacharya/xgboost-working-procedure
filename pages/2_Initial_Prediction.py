import streamlit as st
import time

st.set_page_config(
    page_title="Initial Prediction",
    page_icon="🎯",
    layout="wide"
)

st.title("🎯 Step 1 : Initial Prediction")

st.markdown("---")

st.header("What does XGBoost do first?")

st.info("""
Before building any decision tree, XGBoost **does not know anything** about
individual employees.

So it makes a **very simple prediction** for everyone.

This prediction is called the **Base Prediction**.
""")

st.markdown("---")

st.header("Example Dataset")

data = {
    "Employee": ["A", "B", "C", "D", "E"],
    "Actual": ["Leave", "Stay", "Leave", "Stay", "Stay"]
}

st.table(data)

st.write("Suppose:")

st.success("""
Out of 5 employees,

• 2 employees leave

• 3 employees stay
""")

leave_probability = 40

st.markdown("---")

st.header("Initial Guess")

st.write(
    f"Since **40%** of employees leave, "
    "XGBoost predicts **40%** for everyone."
)

employees = {
    "Employee": ["A", "B", "C", "D", "E"],
    "Prediction (%)": [
        40,
        40,
        40,
        40,
        40
    ]
}

st.table(employees)

st.markdown("---")

st.header("Visualization")

progress = st.progress(0)

value = st.empty()

for i in range(41):
    progress.progress(i)
    value.metric("Leave Probability", f"{i}%")
    time.sleep(0.03)

st.success("Initial Prediction = 40%")

st.markdown("---")

st.header("Why does XGBoost do this?")

st.warning("""
The model has **not built any decision trees yet**.

It simply predicts the average probability of leaving.

Every employee receives the same prediction.

No employee-specific information has been used.
""")

st.markdown("---")

st.header("Prediction Errors")

table = {
    "Employee": ["A", "B", "C", "D", "E"],
    "Actual": [1, 0, 1, 0, 0],
    "Prediction": [0.40, 0.40, 0.40, 0.40, 0.40],
    "Error": [
        "+0.60",
        "-0.40",
        "+0.60",
        "-0.40",
        "-0.40"
    ]
}

st.table(table)

st.info("""
Error = Actual − Prediction

Positive Error → Model underestimated

Negative Error → Model overestimated
""")

st.markdown("---")

st.header("Where do these errors go?")

st.code("""
Employee A  +0.60

Employee B  -0.40

Employee C  +0.60

Employee D  -0.40

Employee E  -0.40
""")

st.success("""
These errors become the learning target
for the **first decision tree**.

Instead of predicting "Leave" directly,

Tree 1 tries to learn these mistakes.
""")

st.markdown("---")

st.header("Student Analogy")

st.info("""
📖 Imagine a teacher gives a test.

Student Score = 40%

The teacher checks every wrong answer.

Instead of teaching everything again,

the teacher explains **only the mistakes**.

This is exactly what XGBoost does.
""")

st.markdown("---")

st.header("Learning Summary")

st.success("""
✔ Step 1 Complete

• No trees yet

• Everyone gets the same prediction

• Errors are calculated

• Tree 1 will learn from these errors

➡ Continue to **3_Tree1.py**
""")

st.balloons()
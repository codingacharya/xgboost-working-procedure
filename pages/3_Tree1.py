import streamlit as st
import time

st.set_page_config(
    page_title="Tree 1 Learning",
    page_icon="🌳",
    layout="wide"
)

st.title("🌳 Step 2 : Tree 1 Learns from Errors")

st.markdown("---")

st.header("What does Tree 1 do?")

st.info("""
Tree 1 does **NOT** predict whether an employee leaves.

Instead, it learns from the **errors** made by the Initial Prediction.

Remember:

Initial Prediction = 40% for everyone.
""")

st.markdown("---")

st.header("Employees and Their Errors")

st.table({
    "Employee":["A","B","C","D","E"],
    "Overtime":["Yes","No","Yes","No","Yes"],
    "Actual":[1,0,1,0,0],
    "Initial Prediction":[0.40,0.40,0.40,0.40,0.40],
    "Error":[0.60,-0.40,0.60,-0.40,-0.40]
})

st.markdown("---")

st.header("Tree 1 looks for a pattern")

st.code("""
              Overtime?
             /        \\
          Yes          No
          /              \\
     Increase          Decrease
     Prediction        Prediction
""")

st.success("""
Tree 1 notices that employees who work overtime
usually have larger positive errors.

So Tree 1 decides:

Overtime = Yes  → Increase prediction

Overtime = No   → Decrease prediction
""")

st.markdown("---")

st.header("Let's Follow Employee A")

st.write("Employee A")

st.table({
    "Feature":["Overtime","Initial Prediction"],
    "Value":["Yes","40%"]
})

st.write("Employee A enters Tree 1...")

time.sleep(1)

st.code("""
        Overtime?

           Yes
            │
            ▼
       Increase +20%
""")

st.success("Tree Output = +20%")

st.markdown("---")

st.header("Updated Prediction")

old = 40
new = 60

progress = st.progress(0)

metric = st.empty()

for i in range(old, new + 1):
    progress.progress(i)
    metric.metric(
        "Leave Probability",
        f"{i}%"
    )
    time.sleep(0.05)

st.success("""
Initial Prediction = 40%

Tree 1 Output = +20%

Final = 60%
""")

st.markdown("---")

st.header("Another Example")

st.write("Employee B")

st.table({
    "Feature":["Overtime","Initial Prediction"],
    "Value":["No","40%"]
})

st.code("""
        Overtime?

            No
             │
             ▼
      Decrease -10%
""")

st.success("""
Prediction

40%

↓

30%
""")

st.markdown("---")

st.header("Before vs After Tree 1")

comparison = {
    "Employee":["A","B","C","D","E"],
    "Initial":[40,40,40,40,40],
    "Tree 1 Prediction":[60,30,60,30,60]
}

st.table(comparison)

st.markdown("---")

st.header("What did Tree 1 learn?")

col1, col2 = st.columns(2)

with col1:

    st.success("""
✔ Overtime is important

✔ Employees working overtime
usually have higher probability
of leaving.
""")

with col2:

    st.warning("""
Tree 1 still makes mistakes.

It only used ONE feature:

Overtime
""")

st.markdown("---")

st.header("Can Tree 1 solve everything?")

st.error("""
No.

Tree 1 only looked at Overtime.

It still doesn't know about:

• Salary

• Job Satisfaction

• Promotion

• Work-Life Balance

So some prediction errors still remain.
""")

st.markdown("---")

st.header("Learning Summary")

st.success("""
Step 2 Complete

✓ Initial Prediction = 40%

✓ Tree 1 learned from errors

✓ Tree 1 used Overtime

✓ Prediction improved

Remaining errors will be learned by Tree 2.
""")

st.markdown("---")

st.subheader("Key Idea")

st.info("""
🧠 A Decision Tree in XGBoost does NOT build the final model.

Each tree contributes only a **small correction**.

Tree 1 corrected the prediction from **40% → 60%**.

The next tree will correct the remaining mistakes.
""")

st.balloons()
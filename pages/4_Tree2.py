import streamlit as st
import time

st.set_page_config(
    page_title="Tree 2 Learning",
    page_icon="🌲",
    layout="wide"
)

st.title("🌲 Step 3 : Tree 2 Learns Remaining Mistakes")

st.markdown("---")

st.header("Did Tree 1 solve everything?")

st.error("""
❌ No.

Tree 1 only looked at **Overtime**.

Some employees are still predicted incorrectly.
""")

st.markdown("---")

st.header("Prediction After Tree 1")

st.table({
    "Employee":["A","B","C","D","E"],
    "Overtime":["Yes","No","Yes","No","Yes"],
    "Job Satisfaction":[1,4,2,3,1],
    "Actual":[1,0,1,0,0],
    "Prediction After Tree 1":[60,30,60,30,60]
})

st.markdown("---")

st.header("Tree 2 looks at the remaining errors")

st.info("""
Tree 2 asks:

**Why are some employees still predicted incorrectly?**

Instead of looking at Overtime again,
it searches for another useful feature.
""")

st.markdown("---")

st.header("Tree 2 discovers Job Satisfaction")

st.code("""
            Job Satisfaction

                 <= 2 ?

             Yes          No
              │            │
          +25%         -10%
""")

st.success("""
Tree 2 learns that

Employees with LOW Job Satisfaction
are much more likely to leave.
""")

st.markdown("---")

st.header("Example : Employee A")

st.table({
    "Feature":["Current Prediction","Job Satisfaction"],
    "Value":["60%","1 (Low)"]
})

st.write("Employee A enters Tree 2...")

time.sleep(1)

st.code("""
Job Satisfaction <= 2

        YES

         │

         ▼

Tree Output = +25%
""")

st.success("Tree 2 increases prediction by 25%")

st.markdown("---")

st.header("Prediction Update")

old = 60
new = 85

progress = st.progress(0)

metric = st.empty()

for i in range(old, new + 1):
    progress.progress(i)

    metric.metric(
        "Leave Probability",
        f"{i}%"
    )

    time.sleep(0.04)

st.success("""
Previous Prediction = 60%

Tree 2 Output = +25%

Updated Prediction = 85%
""")

st.markdown("---")

st.header("Employee B")

st.table({
    "Feature":["Current Prediction","Job Satisfaction"],
    "Value":["30%","4 (High)"]
})

st.code("""
Job Satisfaction <=2 ?

NO

↓

Tree Output = -10%
""")

st.success("""
30%

↓

20%
""")

st.markdown("---")

st.header("Before vs After Tree 2")

st.table({
    "Employee":["A","B","C","D","E"],
    "After Tree 1":[60,30,60,30,60],
    "After Tree 2":[85,20,85,20,85]
})

st.markdown("---")

st.header("What did Tree 2 learn?")

col1,col2=st.columns(2)

with col1:

    st.success("""
✔ Job Satisfaction is important

✔ Low Satisfaction

↓

Higher chance of leaving
""")

with col2:

    st.warning("""
Tree 2 NEVER replaces Tree 1.

Instead,

it ADDS a small correction.
""")

st.markdown("---")

st.header("How Boosting Works")

st.code("""
Initial Prediction

        40%

          +

Tree 1

     +20%

          +

Tree 2

     +25%

----------------

Final

85%
""")

st.info("""
Every new tree adds a **small improvement**.

No tree starts from zero.

Each tree only fixes the mistakes left by previous trees.
""")

st.markdown("---")

st.header("Student Analogy")

st.success("""
📚 Exam Example

Initial Score = 40%

Teacher explains Mistakes

↓

Score = 60%

Teacher again explains remaining mistakes

↓

Score = 85%

Exactly like this,

Tree 2 teaches the model only the remaining mistakes.
""")

st.markdown("---")

st.header("Learning Summary")

st.success("""
✅ Tree 1 learned Overtime

✅ Tree 2 learned Job Satisfaction

✅ Prediction improved from

40%

↓

60%

↓

85%

Still,

there are a few mistakes remaining.

Tree 3 will learn another feature.
""")

st.balloons()
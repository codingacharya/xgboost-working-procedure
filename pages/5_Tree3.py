import streamlit as st
import time

st.set_page_config(
    page_title="Tree 3 Learning",
    page_icon="🌴",
    layout="wide"
)

st.title("🌴 Step 4 : Tree 3 Learns Promotion Delay")

st.markdown("---")

st.header("Has the model become perfect?")

st.warning("""
Not yet!

After Tree 2, the model is much better,
but a few employees are still predicted incorrectly.

Tree 3 now tries to learn **only those remaining mistakes**.
""")

st.markdown("---")

st.header("Prediction After Tree 2")

st.table({
    "Employee":["A","B","C","D","E"],
    "Prediction":[85,20,85,20,85],
    "Years Since Last Promotion":[8,1,6,2,7],
    "Actual":["Leave","Stay","Leave","Stay","Stay"]
})

st.markdown("---")

st.header("Tree 3 Searches for Another Pattern")

st.info("""
Tree 3 asks:

"Is there another feature that explains the remaining mistakes?"

After checking the data,
it discovers that employees waiting a long time for promotion
are more likely to leave.
""")

st.markdown("---")

st.header("Decision Tree 3")

st.code("""
        Years Since Last Promotion

                > 5 ?

             Yes      No

           +10%      -5%
""")

st.success("""
Rule Learned

Promotion Delay > 5 Years

↓

Increase Leave Probability
""")

st.markdown("---")

st.header("Employee A Walks Through Tree 3")

st.table({
    "Feature":["Current Prediction","Years Since Last Promotion"],
    "Value":["85%","8 Years"]
})

st.write("Employee A enters Tree 3...")

time.sleep(1)

st.code("""
Years Since Last Promotion > 5 ?

            YES

             │

             ▼

Tree Output = +10%
""")

st.success("Tree 3 adds another small correction (+10%).")

st.markdown("---")

st.header("Prediction Update")

old = 85
new = 95

progress = st.progress(old)

metric = st.empty()

for i in range(old, new + 1):
    progress.progress(i)
    metric.metric("Leave Probability", f"{i}%")
    time.sleep(0.05)

st.success("""
Previous Prediction = 85%

Tree 3 Contribution = +10%

New Prediction = 95%
""")

st.markdown("---")

st.header("Employee B Example")

st.table({
    "Feature":["Current Prediction","Years Since Last Promotion"],
    "Value":["20%","1 Year"]
})

st.code("""
Promotion Delay >5 ?

NO

↓

Tree Output = -5%
""")

st.success("""
20%

↓

15%
""")

st.markdown("---")

st.header("Learning Progress")

st.table({
    "Stage":[
        "Initial Prediction",
        "Tree 1",
        "Tree 2",
        "Tree 3"
    ],
    "Prediction":[
        "40%",
        "60%",
        "85%",
        "95%"
    ]
})

st.markdown("---")

st.header("How XGBoost is Learning")

st.code("""
Initial Prediction

        40%

          +

Tree 1

Overtime

       +20%

          +

Tree 2

Job Satisfaction

       +25%

          +

Tree 3

Promotion Delay

       +10%

--------------------

Final Prediction

95%
""")

st.info("""
Notice something important:

Tree 3 does NOT replace Tree 1 or Tree 2.

Instead, it ADDS another correction.

Every tree contributes a small improvement.
""")

st.markdown("---")

st.header("Teacher Analogy")

st.success("""
📚 Think of a student taking an exam.

First Attempt

40%

↓

Teacher explains mistakes.

↓

60%

↓

Teacher explains remaining mistakes.

↓

85%

↓

Teacher explains the last few mistakes.

↓

95%

Exactly the same happens in XGBoost.

Each tree acts like a teacher,
helping the model improve little by little.
""")

st.markdown("---")

st.header("How Errors Become Smaller")

errors = [
    ("Initial Prediction", 60),
    ("After Tree 1", 35),
    ("After Tree 2", 15),
    ("After Tree 3", 5)
]

for stage, err in errors:
    st.write(f"**{stage}**")
    st.progress(100 - err)
    st.caption(f"Remaining Error: {err}%")

st.markdown("---")

st.header("Key Concept")

st.success("""
Boosting = Learning from Previous Mistakes

✔ Tree 1 learns Overtime

✔ Tree 2 learns Job Satisfaction

✔ Tree 3 learns Promotion Delay

Each new tree learns something NEW.

Together they become a powerful model.
""")

st.markdown("---")

st.header("Learning Summary")

st.success("""
✅ Initial Prediction = 40%

↓

✅ Tree 1 = 60%

↓

✅ Tree 2 = 85%

↓

✅ Tree 3 = 95%

The prediction becomes more accurate after each tree.

This is the essence of XGBoost.
""")

st.info("""
➡ Next, continue to **6_Final_Prediction.py**
to see how all the trees combine to produce the final prediction.
""")

st.balloons()
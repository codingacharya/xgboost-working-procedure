import streamlit as st
import time

st.set_page_config(
    page_title="Final Prediction",
    page_icon="🎯",
    layout="wide"
)

st.title("🎯 Step 5 : Final Prediction")

st.markdown("---")

st.header("How does XGBoost make the Final Prediction?")

st.info("""
XGBoost does NOT use only one decision tree.

Instead,

✔ Tree 1 makes a small correction.

✔ Tree 2 makes another correction.

✔ Tree 3 makes another correction.

Finally,

all corrections are added together to make the final prediction.
""")

st.markdown("---")

st.header("Employee Example")

st.table({
    "Feature":[
        "Age",
        "Salary",
        "Overtime",
        "Job Satisfaction",
        "Years Since Promotion"
    ],
    "Value":[
        "26",
        "$4,000",
        "Yes",
        "1 (Low)",
        "8 Years"
    ]
})

st.markdown("---")

st.header("Prediction Journey")

st.success("Let's see how every tree improves the prediction.")

prediction = 40

progress = st.progress(0)

metric = st.empty()

steps = [
    ("Initial Prediction",40),
    ("Tree 1 (Overtime)",60),
    ("Tree 2 (Job Satisfaction)",85),
    ("Tree 3 (Promotion Delay)",95)
]

for title,value in steps:

    st.subheader(title)

    while prediction < value:
        prediction += 1
        progress.progress(prediction)
        metric.metric(
            "Leave Probability",
            f"{prediction}%"
        )
        time.sleep(0.03)

    st.success(f"{title} = {value}%")

st.markdown("---")

st.header("How Each Tree Contributed")

st.table({
    "Stage":[
        "Initial Prediction",
        "Tree 1",
        "Tree 2",
        "Tree 3"
    ],
    "Contribution":[
        "40%",
        "+20%",
        "+25%",
        "+10%"
    ],
    "Prediction":[
        "40%",
        "60%",
        "85%",
        "95%"
    ]
})

st.markdown("---")

st.header("Mathematical View")

st.code("""
Initial Prediction

40%

+

Tree 1 Output

+20%

+

Tree 2 Output

+25%

+

Tree 3 Output

+10%

------------------------

Final Prediction

95%
""")

st.success("""
Notice:

Every tree contributes only a small correction.

No tree replaces the previous one.
""")

st.markdown("---")

st.header("Prediction Confidence")

st.metric(
    label="Final Leave Probability",
    value="95%"
)

if prediction >= 60:

    st.error("""
Prediction

Employee is likely to Leave
""")

else:

    st.success("""
Prediction

Employee is likely to Stay
""")

st.markdown("---")

st.header("Visual Learning")

st.progress(95)

st.write("Prediction Confidence")

st.write("""
🟩 0–40%  → Low Risk

🟨 41–70% → Medium Risk

🟥 71–100% → High Risk
""")

st.markdown("---")

st.header("What if another Tree is Added?")

st.warning("""
Suppose Tree 4 learns Salary.

Tree 5 learns Work-Life Balance.

Tree 6 learns Distance from Home.

Each new tree keeps reducing the remaining error.

This continues until the model becomes very accurate.
""")

st.markdown("---")

st.header("Complete Learning Process")

st.code("""
Training Dataset

        │

        ▼

Initial Prediction

40%

        │

        ▼

Tree 1

Overtime

↓

60%

        │

        ▼

Tree 2

Job Satisfaction

↓

85%

        │

        ▼

Tree 3

Promotion Delay

↓

95%

        │

        ▼

Final Prediction
""")

st.markdown("---")

st.header("Teacher Analogy")

st.success("""
Imagine a student preparing for an exam.

Attempt 1

Score = 40%

↓

Teacher explains mistakes

↓

Score = 60%

↓

Teacher explains remaining mistakes

↓

Score = 85%

↓

Teacher explains final mistakes

↓

Score = 95%

Exactly the same happens in XGBoost.

Every tree teaches the model something new.
""")

st.markdown("---")

st.header("Key Points")

st.success("""
✔ XGBoost uses MANY small trees.

✔ Each tree learns from previous mistakes.

✔ Predictions improve step by step.

✔ Final Prediction is the SUM of all corrections.

✔ This process is called BOOSTING.
""")

st.markdown("---")

st.header("Final Summary")

st.table({
    "Concept":[
        "Initial Guess",
        "Tree 1",
        "Tree 2",
        "Tree 3",
        "Final Prediction"
    ],
    "Explanation":[
        "Average Probability",
        "Learns Overtime",
        "Learns Job Satisfaction",
        "Learns Promotion Delay",
        "Combines All Trees"
    ]
})

st.balloons()

st.success("""
🎉 Congratulations!

You have now learned the complete workflow of XGBoost:

Dataset
↓

Initial Prediction
↓

Tree 1
↓

Tree 2
↓

Tree 3
↓

Final Prediction

In the next page, you'll see **how the prediction error decreases after every tree**, making the model more accurate.
""")
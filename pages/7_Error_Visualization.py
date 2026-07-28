import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd

st.set_page_config(
    page_title="Error Visualization",
    page_icon="📉",
    layout="wide"
)

st.title("📉 Step 6 : Error Reduction in XGBoost")

st.markdown("---")

st.header("Why do we need multiple trees?")

st.info("""
The goal of XGBoost is to **reduce prediction error**.

Each new decision tree learns from the mistakes of the previous trees.

As more trees are added:

✅ Error decreases

✅ Prediction becomes more accurate
""")

st.markdown("---")

# ------------------------------------
# Example Employee
# ------------------------------------

st.header("Employee Example")

employee = pd.DataFrame({
    "Feature": [
        "Age",
        "Salary",
        "Overtime",
        "Job Satisfaction",
        "Promotion Delay"
    ],
    "Value": [
        26,
        "$4000",
        "Yes",
        "Low",
        "8 Years"
    ]
})

st.table(employee)

st.markdown("---")

# ------------------------------------
# Prediction Improvement
# ------------------------------------

st.header("Prediction Improvement")

prediction = pd.DataFrame({

    "Stage":[
        "Initial",
        "Tree 1",
        "Tree 2",
        "Tree 3"
    ],

    "Probability":[
        40,
        60,
        85,
        95
    ]
})

fig = px.line(
    prediction,
    x="Stage",
    y="Probability",
    markers=True,
    title="Prediction Improves After Every Tree"
)

st.plotly_chart(fig, use_container_width=True)

st.success("""
Notice how the prediction gradually becomes more accurate.

40% → 60% → 85% → 95%
""")

st.markdown("---")

# ------------------------------------
# Error Reduction
# ------------------------------------

st.header("Prediction Error")

error = pd.DataFrame({

    "Stage":[
        "Initial",
        "Tree 1",
        "Tree 2",
        "Tree 3"
    ],

    "Error":[
        60,
        35,
        15,
        5
    ]
})

fig2 = px.bar(
    error,
    x="Stage",
    y="Error",
    text="Error",
    title="Error Reduces After Every Tree"
)

st.plotly_chart(fig2, use_container_width=True)

st.error("""
The remaining prediction error becomes smaller after every tree.
""")

st.markdown("---")

# ------------------------------------
# Student Analogy
# ------------------------------------

st.header("Student Analogy")

score = pd.DataFrame({

    "Attempt":[
        "Exam 1",
        "Teacher Help",
        "Teacher Help Again",
        "Final Exam"
    ],

    "Score":[
        40,
        60,
        85,
        95
    ]
})

fig3 = px.line(
    score,
    x="Attempt",
    y="Score",
    markers=True,
    title="Student Learns from Mistakes"
)

st.plotly_chart(fig3, use_container_width=True)

st.success("""
Every time the teacher explains mistakes,
the student improves.

XGBoost works exactly the same way.
""")

st.markdown("---")

# ------------------------------------
# Tree Contributions
# ------------------------------------

st.header("How Much Did Each Tree Contribute?")

contribution = pd.DataFrame({

    "Tree":[
        "Initial",
        "Tree 1",
        "Tree 2",
        "Tree 3"
    ],

    "Contribution":[
        40,
        20,
        25,
        10
    ]
})

fig4 = px.bar(
    contribution,
    x="Tree",
    y="Contribution",
    text="Contribution",
    title="Contribution of Every Tree"
)

st.plotly_chart(fig4, use_container_width=True)

st.info("""
Every tree makes only a **small correction**.

Many small corrections together produce a strong model.
""")

st.markdown("---")

# ------------------------------------
# Learning Timeline
# ------------------------------------

st.header("Learning Timeline")

st.code("""
Training Data
      │
      ▼
Initial Prediction (40%)

      │
      ▼
Tree 1
Learns Overtime

Prediction = 60%

Error = 35%

      │
      ▼
Tree 2
Learns Job Satisfaction

Prediction = 85%

Error = 15%

      │
      ▼
Tree 3
Learns Promotion Delay

Prediction = 95%

Error = 5%

      │
      ▼
Final Model
""")

st.markdown("---")

# ------------------------------------
# Important Concept
# ------------------------------------

st.header("Key Observation")

col1, col2 = st.columns(2)

with col1:

    st.success("""
✔ Prediction Increases

40%

↓

60%

↓

85%

↓

95%
""")

with col2:

    st.error("""
✔ Error Decreases

60%

↓

35%

↓

15%

↓

5%
""")

st.markdown("---")

# ------------------------------------
# Interactive Slider
# ------------------------------------

st.header("Interactive Learning")

tree = st.slider(
    "Move through Trees",
    0,
    3,
    0
)

probability = [40,60,85,95]
errors = [60,35,15,5]

st.metric(
    "Prediction",
    f"{probability[tree]}%"
)

st.metric(
    "Remaining Error",
    f"{errors[tree]}%"
)

if tree == 0:
    st.warning("No trees have been built yet.")

elif tree == 1:
    st.info("Tree 1 corrected mistakes using Overtime.")

elif tree == 2:
    st.info("Tree 2 corrected remaining mistakes using Job Satisfaction.")

else:
    st.success("Tree 3 corrected the last few mistakes.")

st.markdown("---")

# ------------------------------------
# Final Summary
# ------------------------------------

st.success("""
🎯 Main Idea of Boosting

Initial Prediction

↓

Find Errors

↓

Build Tree 1

↓

Reduce Error

↓

Build Tree 2

↓

Reduce More Error

↓

Build Tree 3

↓

Reduce Error Again

↓

Final Accurate Prediction

This is why XGBoost is called **Gradient Boosting**.
""")

st.balloons()
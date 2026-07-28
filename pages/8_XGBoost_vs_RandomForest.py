import streamlit as st
import plotly.graph_objects as go
import pandas as pd

st.set_page_config(
    page_title="XGBoost vs Random Forest",
    page_icon="⚔️",
    layout="wide"
)

st.title("⚔️ XGBoost vs Random Forest")

st.markdown("---")

st.header("Two Popular Tree-Based Algorithms")

col1, col2 = st.columns(2)

with col1:
    st.success("""
### 🌳 Random Forest

• Many Decision Trees

• Trees are Independent

• Built in Parallel

• Final Answer = Majority Voting

• Does NOT learn from previous mistakes
""")

with col2:
    st.info("""
### 🚀 XGBoost

• Many Decision Trees

• Trees are Sequential

• One Tree After Another

• Each Tree Learns Previous Errors

• Final Answer = Sum of Small Improvements
""")

st.markdown("---")

st.header("Visual Comparison")

col1, col2 = st.columns(2)

with col1:

    st.subheader("🌳 Random Forest")

    st.code("""
Training Data
      │
      ├────────► Tree 1
      │
      ├────────► Tree 2
      │
      ├────────► Tree 3
      │
      └────────► Tree 4

            │

            ▼

     Majority Voting

            │

            ▼

     Final Prediction
""")

with col2:

    st.subheader("🚀 XGBoost")

    st.code("""
Training Data

      │

      ▼

Initial Prediction

      │

      ▼

Tree 1

      │

      ▼

Tree 2

(Learns Tree 1 Errors)

      │

      ▼

Tree 3

(Learns Tree 2 Errors)

      │

      ▼

Final Prediction
""")

st.markdown("---")

st.header("Example")

st.write("Employee Information")

employee = pd.DataFrame({

    "Feature":[
        "Overtime",
        "Job Satisfaction",
        "Promotion Delay"
    ],

    "Value":[
        "Yes",
        "Low",
        "8 Years"
    ]

})

st.table(employee)

st.markdown("---")

st.header("How Random Forest Predicts")

st.write("Every tree predicts independently.")

rf = pd.DataFrame({

    "Tree":[
        "Tree 1",
        "Tree 2",
        "Tree 3",
        "Tree 4",
        "Tree 5"
    ],

    "Prediction":[
        "Leave",
        "Leave",
        "Stay",
        "Leave",
        "Stay"
    ]

})

st.table(rf)

st.success("""
Voting Result

Leave = 3 Votes

Stay = 2 Votes

Final Prediction = Leave
""")

st.markdown("---")

st.header("How XGBoost Predicts")

xgb = pd.DataFrame({

    "Stage":[
        "Initial Prediction",
        "Tree 1",
        "Tree 2",
        "Tree 3"
    ],

    "Probability":[
        "40%",
        "60%",
        "85%",
        "95%"
    ]

})

st.table(xgb)

st.info("""
Every tree improves the prediction.

40%

↓

60%

↓

85%

↓

95%
""")

st.markdown("---")

st.header("Learning Process")

comparison = pd.DataFrame({

    "Stage":[
        "Initial",
        "After Tree 1",
        "After Tree 2",
        "After Tree 3"
    ],

    "Prediction":[
        40,
        60,
        85,
        95
    ]

})

fig = go.Figure()

fig.add_trace(go.Scatter(
    x=comparison["Stage"],
    y=comparison["Prediction"],
    mode="lines+markers",
    name="XGBoost"
))

st.plotly_chart(fig, use_container_width=True)

st.success("""
Notice that XGBoost becomes better after every tree.
""")

st.markdown("---")

st.header("Important Difference")

table = pd.DataFrame({

    "Feature":[
        "Tree Building",
        "Learning Style",
        "Error Correction",
        "Prediction Method",
        "Speed",
        "Accuracy",
        "Overfitting"
    ],

    "Random Forest":[
        "Parallel",
        "Independent",
        "No",
        "Voting",
        "Fast",
        "Good",
        "Low"
    ],

    "XGBoost":[
        "Sequential",
        "Boosting",
        "Yes",
        "Adds Corrections",
        "Slightly Slower",
        "Very High",
        "Controlled using Regularization"
    ]

})

st.table(table)

st.markdown("---")

st.header("Student Analogy")

col1, col2 = st.columns(2)

with col1:

    st.success("""
### 🌳 Random Forest

Imagine 5 students solve the same question independently.

Student 1 ✔

Student 2 ✔

Student 3 ✖

Student 4 ✔

Student 5 ✖

Teacher selects the majority answer.
""")

with col2:

    st.info("""
### 🚀 XGBoost

Imagine one student solves a question.

Teacher checks mistakes.

Student improves.

Teacher checks again.

Student improves again.

Final answer becomes almost perfect.
""")

st.markdown("---")

st.header("Interactive Quiz")

answer = st.radio(

    "Which algorithm learns from previous mistakes?",

    [
        "Random Forest",
        "XGBoost"
    ]

)

if answer == "XGBoost":

    st.success("🎉 Correct!")

else:

    st.error("❌ Incorrect. Random Forest trees are independent.")

st.markdown("---")

st.header("When Should We Use Them?")

col1, col2 = st.columns(2)

with col1:

    st.success("""
### Choose Random Forest

✔ Small Projects

✔ Fast Training

✔ Easy to Understand

✔ Less Parameter Tuning
""")

with col2:

    st.info("""
### Choose XGBoost

✔ Highest Accuracy

✔ Kaggle Competitions

✔ Structured Data

✔ Customer Churn

✔ Employee Attrition

✔ Fraud Detection

✔ Credit Risk
""")

st.markdown("---")

st.header("Summary")

st.success("""
🌳 Random Forest

• Independent Trees

• Parallel Learning

• Voting

--------------------------------

🚀 XGBoost

• Sequential Trees

• Learns from Mistakes

• Adds Small Corrections

• Better Accuracy

--------------------------------

This is why XGBoost often outperforms Random Forest on structured datasets.
""")

st.balloons()
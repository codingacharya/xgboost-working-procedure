import streamlit as st
import time
import pandas as pd
import plotly.express as px


# -------------------------------------------------
# Page Title
# -------------------------------------------------
def page_title(title, emoji="🌳"):
    st.title(f"{emoji} {title}")
    st.markdown("---")


# -------------------------------------------------
# Employee Example
# -------------------------------------------------
def employee_example():

    employee = pd.DataFrame({
        "Feature": [
            "Age",
            "Salary",
            "Overtime",
            "Job Satisfaction",
            "Years Since Promotion"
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


# -------------------------------------------------
# Animated Progress
# -------------------------------------------------
def animate_prediction(start, end, label="Leave Probability"):

    progress = st.progress(start)

    metric = st.empty()

    for i in range(start, end + 1):

        progress.progress(i)

        metric.metric(label, f"{i}%")

        time.sleep(0.03)


# -------------------------------------------------
# Tree Diagram
# -------------------------------------------------
def show_tree(title, feature, yes_text, no_text):

    st.subheader(title)

    st.code(f"""
                {feature} ?

              Yes        No

          {yes_text}      {no_text}
    """)


# -------------------------------------------------
# Summary Box
# -------------------------------------------------
def summary_box(text):

    st.success(text)


# -------------------------------------------------
# Info Box
# -------------------------------------------------
def info(text):

    st.info(text)


# -------------------------------------------------
# Warning Box
# -------------------------------------------------
def warning(text):

    st.warning(text)


# -------------------------------------------------
# Error Box
# -------------------------------------------------
def error(text):

    st.error(text)


# -------------------------------------------------
# Prediction Table
# -------------------------------------------------
def prediction_table():

    df = pd.DataFrame({

        "Stage": [
            "Initial Prediction",
            "Tree 1",
            "Tree 2",
            "Tree 3"
        ],

        "Prediction": [
            "40%",
            "60%",
            "85%",
            "95%"
        ]
    })

    st.table(df)


# -------------------------------------------------
# Learning Flow
# -------------------------------------------------
def learning_flow():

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


# -------------------------------------------------
# Error Reduction Chart
# -------------------------------------------------
def error_chart():

    df = pd.DataFrame({

        "Tree": [
            "Initial",
            "Tree 1",
            "Tree 2",
            "Tree 3"
        ],

        "Remaining Error": [
            60,
            35,
            15,
            5
        ]
    })

    fig = px.bar(
        df,
        x="Tree",
        y="Remaining Error",
        text="Remaining Error",
        title="Error Reduces After Every Tree"
    )

    st.plotly_chart(fig, use_container_width=True)


# -------------------------------------------------
# Prediction Improvement Chart
# -------------------------------------------------
def prediction_chart():

    df = pd.DataFrame({

        "Stage": [
            "Initial",
            "Tree 1",
            "Tree 2",
            "Tree 3"
        ],

        "Prediction": [
            40,
            60,
            85,
            95
        ]
    })

    fig = px.line(
        df,
        x="Stage",
        y="Prediction",
        markers=True,
        title="Prediction Improves After Every Tree"
    )

    st.plotly_chart(fig, use_container_width=True)


# -------------------------------------------------
# Teacher Analogy
# -------------------------------------------------
def teacher_story():

    st.success("""
📚 Teacher Analogy

Exam Score

40%

↓

Teacher explains mistakes

↓

60%

↓

Teacher explains again

↓

85%

↓

Teacher explains final mistakes

↓

95%

Exactly the same happens in XGBoost.

Each tree learns from the mistakes
made by previous trees.
""")


# -------------------------------------------------
# Random Forest Diagram
# -------------------------------------------------
def random_forest_diagram():

    st.code("""
             Dataset

                │

      ┌─────────┼─────────┐

      ▼         ▼         ▼

    Tree1     Tree2     Tree3

      ▼         ▼         ▼

      Vote      Vote      Vote

             ▼

      Majority Voting

             ▼

      Final Prediction
""")


# -------------------------------------------------
# XGBoost Diagram
# -------------------------------------------------
def xgboost_diagram():

    st.code("""
Training Data

      │

      ▼

Initial Prediction

40%

      │

      ▼

Tree 1

↓

60%

      │

      ▼

Tree 2

↓

85%

      │

      ▼

Tree 3

↓

95%

      │

      ▼

Final Prediction
""")


# -------------------------------------------------
# Footer
# -------------------------------------------------
def footer():

    st.markdown("---")

    st.caption(
        "🌳 XGBoost Learning Simulator | Developed using Streamlit"
    )
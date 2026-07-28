import streamlit as st

st.set_page_config(
    page_title="Introduction to XGBoost",
    page_icon="🌳",
    layout="wide"
)

st.title("🌳 Introduction to XGBoost")

st.markdown("---")

st.header("What is XGBoost?")

st.info("""
**XGBoost** stands for **Extreme Gradient Boosting**.

It is one of the most popular Machine Learning algorithms used for:

- Employee Attrition Prediction
- Loan Approval
- Fraud Detection
- House Price Prediction
- Disease Prediction
- Customer Churn Prediction
""")

st.markdown("---")

st.header("Why is XGBoost Powerful?")

col1, col2 = st.columns(2)

with col1:

    st.success("""
✅ High Accuracy

✅ Fast Training

✅ Handles Missing Values

✅ Prevents Overfitting

✅ Works well on Structured Data
""")

with col2:

    st.image(
        "https://upload.wikimedia.org/wikipedia/commons/7/76/Decision_Tree.png",
        caption="Decision Tree (Example)",
        use_container_width=True
    )

st.markdown("---")

st.header("How Does XGBoost Learn?")

st.markdown("""
Imagine a teacher checking a student's exam.

### First Attempt

Student scores **20%**

Teacher checks mistakes.

↓

### Second Attempt

Student improves to **40%**

Teacher again checks mistakes.

↓

### Third Attempt

Student improves to **65%**

Teacher again explains mistakes.

↓

### Fourth Attempt

Student scores **90%**
""")

st.success("""
Every time the teacher explains only the mistakes,
the student becomes better.

XGBoost works exactly like this.
""")

st.markdown("---")

st.header("XGBoost Learning Flow")

st.code("""
Training Dataset
        │
        ▼
Initial Prediction
        │
        ▼
Tree 1
(Learn Mistakes)
        │
        ▼
Tree 2
(Correct Remaining Mistakes)
        │
        ▼
Tree 3
(Correct More Mistakes)
        │
        ▼
Tree 4
        │
        ▼
Final Prediction
""")

st.markdown("---")

st.header("Example: Employee Attrition")

st.write("Suppose we have one employee.")

employee = {
    "Age": 26,
    "Salary": "$4,000",
    "Overtime": "Yes",
    "Job Satisfaction": "Low",
    "Promotion Delay": "8 Years"
}

st.table(employee)

st.warning("""
Question:

Will this employee leave the company?

Let's see how XGBoost answers this step by step.
""")

st.markdown("---")

st.header("Learning Objectives")

st.checkbox("Understand Boosting", value=True)

st.checkbox("Understand Decision Trees", value=True)

st.checkbox("Understand Residual Errors", value=False)

st.checkbox("Understand Sequential Learning", value=False)

st.checkbox("Understand Final Prediction", value=False)

st.markdown("---")

st.info("""
➡️ Click **'2_Initial_Prediction'** from the left sidebar
to begin the XGBoost learning process.
""")
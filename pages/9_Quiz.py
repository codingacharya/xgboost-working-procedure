import streamlit as st

st.set_page_config(
    page_title="XGBoost Quiz",
    page_icon="📝",
    layout="wide"
)

st.title("📝 XGBoost Learning Quiz")

st.markdown("---")

st.header("🎯 Test Your Knowledge")

st.info("""
Answer the following questions to check your understanding of XGBoost.
Each correct answer gives you **10 points**.
""")

score = 0

# ---------------------------------------------------
# Question 1
# ---------------------------------------------------

q1 = st.radio(
    "1. What does XGBoost stand for?",
    [
        "Extreme Gradient Boosting",
        "Extra Graph Boost",
        "Extended Graph Booster",
        "Extreme Graph Builder"
    ]
)

if q1 == "Extreme Gradient Boosting":
    score += 10

st.markdown("---")

# ---------------------------------------------------

q2 = st.radio(
    "2. What is the first prediction made by XGBoost?",
    [
        "Random Prediction",
        "Average Prediction (Base Prediction)",
        "Decision Tree Prediction",
        "Neural Network Prediction"
    ]
)

if q2 == "Average Prediction (Base Prediction)":
    score += 10

st.markdown("---")

# ---------------------------------------------------

q3 = st.radio(
    "3. Tree 1 mainly learns:",
    [
        "The previous model's errors",
        "Random values",
        "Future data",
        "Test dataset"
    ]
)

if q3 == "The previous model's errors":
    score += 10

st.markdown("---")

# ---------------------------------------------------

q4 = st.radio(
    "4. What is Boosting?",
    [
        "Building trees independently",
        "Learning from previous mistakes",
        "Deleting decision trees",
        "Using only one tree"
    ]
)

if q4 == "Learning from previous mistakes":
    score += 10

st.markdown("---")

# ---------------------------------------------------

q5 = st.radio(
    "5. Which algorithm uses Majority Voting?",
    [
        "XGBoost",
        "Random Forest",
        "Linear Regression",
        "K-Means"
    ]
)

if q5 == "Random Forest":
    score += 10

st.markdown("---")

# ---------------------------------------------------

q6 = st.radio(
    "6. Which algorithm learns sequentially?",
    [
        "Random Forest",
        "Decision Tree",
        "XGBoost",
        "Naive Bayes"
    ]
)

if q6 == "XGBoost":
    score += 10

st.markdown("---")

# ---------------------------------------------------

q7 = st.radio(
    "7. After Tree 1, what does Tree 2 learn?",
    [
        "The original dataset only",
        "Remaining prediction errors",
        "Random samples",
        "Nothing"
    ]
)

if q7 == "Remaining prediction errors":
    score += 10

st.markdown("---")

# ---------------------------------------------------

q8 = st.radio(
    "8. Which feature did Tree 2 learn in our example?",
    [
        "Salary",
        "Age",
        "Job Satisfaction",
        "Gender"
    ]
)

if q8 == "Job Satisfaction":
    score += 10

st.markdown("---")

# ---------------------------------------------------

q9 = st.radio(
    "9. Final prediction in XGBoost is:",
    [
        "Output of only one tree",
        "Average of all trees",
        "Sum of corrections from all trees",
        "Randomly selected"
    ]
)

if q9 == "Sum of corrections from all trees":
    score += 10

st.markdown("---")

# ---------------------------------------------------

q10 = st.radio(
    "10. Which statement is TRUE?",
    [
        "Random Forest trees learn from each other",
        "XGBoost trees are built independently",
        "Each XGBoost tree corrects previous mistakes",
        "Only one tree is used in XGBoost"
    ]
)

if q10 == "Each XGBoost tree corrects previous mistakes":
    score += 10

st.markdown("---")

# ---------------------------------------------------
# Submit Button
# ---------------------------------------------------

if st.button("📊 Show Result"):

    st.header("Quiz Result")

    st.metric("Your Score", f"{score}/100")

    progress = score / 100

    st.progress(progress)

    if score == 100:

        st.balloons()

        st.success("""
🏆 Outstanding!

You have mastered the basic concepts of XGBoost.

You now understand:

✅ Initial Prediction

✅ Decision Trees

✅ Residual Errors

✅ Boosting

✅ Sequential Learning

✅ XGBoost vs Random Forest
""")

    elif score >= 80:

        st.success("""
🎉 Excellent!

You have a strong understanding of XGBoost.
""")

    elif score >= 60:

        st.info("""
👍 Good Job!

Review the previous pages once more to strengthen your understanding.
""")

    else:

        st.error("""
📖 Keep Practicing!

Go through the learning pages again and retake the quiz.
""")

    st.markdown("---")

    st.header("Correct Answers")

    answers = {
        "Question": [
            "Q1", "Q2", "Q3", "Q4", "Q5",
            "Q6", "Q7", "Q8", "Q9", "Q10"
        ],
        "Correct Answer": [
            "Extreme Gradient Boosting",
            "Average Prediction",
            "Learns Previous Errors",
            "Learning from Previous Mistakes",
            "Random Forest",
            "XGBoost",
            "Remaining Errors",
            "Job Satisfaction",
            "Sum of Corrections",
            "Each Tree Corrects Previous Mistakes"
        ]
    }

    st.table(answers)

    st.markdown("---")

    st.header("🎓 Course Completion")

    if score >= 80:
        st.success("""
🎉 Congratulations!

You have successfully completed the **XGBoost Learning Simulator**.

### You learned:
- 🌱 Initial Prediction
- 🌳 Tree 1
- 🌲 Tree 2
- 🌴 Tree 3
- 🎯 Final Prediction
- 📉 Error Reduction
- ⚔️ XGBoost vs Random Forest
- 📝 Quiz

Keep exploring real-world ML problems using XGBoost!
""")
    else:
        st.warning("""
Review the learning pages and try the quiz again to improve your score.
""")
import streamlit as st
import time

st.set_page_config(page_title="XGBoost Visualizer", layout="wide")

st.title("🌳 XGBoost Learning Visualizer")
st.markdown("## Learn XGBoost Step by Step")

st.divider()

# -------------------------
# Employee Input
# -------------------------

st.sidebar.header("Employee Details")

age = st.sidebar.slider("Age", 20, 60, 26)

salary = st.sidebar.slider(
    "Monthly Salary ($)",
    2000,
    20000,
    4000
)

overtime = st.sidebar.selectbox(
    "Overtime",
    ["Yes", "No"]
)

job_sat = st.sidebar.slider(
    "Job Satisfaction",
    1,
    4,
    1
)

promotion = st.sidebar.slider(
    "Years Since Last Promotion",
    0,
    10,
    8
)

st.divider()

st.subheader("Employee")

st.write(f"**Age:** {age}")
st.write(f"**Salary:** ${salary}")
st.write(f"**Overtime:** {overtime}")
st.write(f"**Job Satisfaction:** {job_sat}")
st.write(f"**Years Since Promotion:** {promotion}")

st.divider()

# -------------------------
# Start Simulation
# -------------------------

if st.button("▶ Start XGBoost Learning"):

    probability = 20

    st.header("Step 1 : Initial Prediction")

    st.info(
        "Initially, the model doesn't know much.\n"
        "It predicts everyone has a 20% chance of leaving."
    )

    bar = st.progress(probability)

    st.metric("Leave Probability", f"{probability}%")

    time.sleep(2)

    st.divider()

    ##################################################

    st.header("Step 2 : Tree 1 Learns Overtime")

    st.code("""
            Overtime?

            Yes      No

          +20%      -5%
    """)

    if overtime == "Yes":

        st.success("Employee works overtime.")

        probability += 20

    else:

        st.success("Employee doesn't work overtime.")

        probability -= 5

    bar.progress(probability)

    st.metric("Updated Probability", f"{probability}%")

    st.info(
        "Tree 1 discovered that employees working overtime "
        "are more likely to leave."
    )

    time.sleep(2)

    st.divider()

    ##################################################

    st.header("Step 3 : Tree 2 Learns Job Satisfaction")

    st.code("""
        Job Satisfaction

          <=2 ?

        Yes      No

      +25%     -10%
    """)

    if job_sat <= 2:

        probability += 25

        st.success("Low Job Satisfaction")

    else:

        probability -= 10

        st.success("High Job Satisfaction")

    bar.progress(min(probability,100))

    st.metric("Updated Probability", f"{probability}%")

    st.info(
        "Tree 2 focuses on mistakes left by Tree 1.\n"
        "It finds that low job satisfaction is another important factor."
    )

    time.sleep(2)

    st.divider()

    ##################################################

    st.header("Step 4 : Tree 3 Learns Promotion Delay")

    st.code("""
        Years Since Promotion

             >5 ?

        Yes        No

      +15%      -5%
    """)

    if promotion > 5:

        probability += 15

        st.success("Promotion delayed")

    else:

        probability -= 5

        st.success("Recently promoted")

    probability = max(0, min(probability,100))

    bar.progress(probability)

    st.metric("Updated Probability", f"{probability}%")

    st.info(
        "Tree 3 learns another pattern.\n"
        "Employees waiting a long time for promotion often resign."
    )

    time.sleep(2)

    st.divider()

    ##################################################

    st.header("Step 5 : Tree 4 Learns Salary")

    st.code("""
        Salary

      < $5000 ?

      Yes      No

    +10%     -10%
    """)

    if salary < 5000:

        probability += 10

        st.success("Low Salary")

    else:

        probability -= 10

        st.success("Good Salary")

    probability = max(0, min(probability,100))

    bar.progress(probability)

    st.metric("Updated Probability", f"{probability}%")

    st.info(
        "Tree 4 corrects the remaining mistakes.\n"
        "Low salary increases the probability of leaving."
    )

    time.sleep(2)

    st.divider()

    ##################################################

    st.header("Final Prediction")

    if probability >= 60:

        st.error(
            f"Employee is likely to Leave\n\n"
            f"Probability = {probability}%"
        )

    else:

        st.success(
            f"Employee is likely to Stay\n\n"
            f"Probability = {probability}%"
        )

    st.divider()

    st.subheader("How XGBoost Learned")

    st.table({

        "Tree":[
            "Initial",
            "Tree 1",
            "Tree 2",
            "Tree 3",
            "Tree 4"
        ],

        "Learns":[
            "Average Probability",
            "Overtime",
            "Job Satisfaction",
            "Promotion Delay",
            "Salary"
        ]

    })

    st.success(
        """
Each tree learns **only from the mistakes of the previous tree**.

Tree 1 → Overtime

↓

Tree 2 → Corrects mistakes using Job Satisfaction

↓

Tree 3 → Corrects remaining mistakes using Promotion

↓

Tree 4 → Corrects remaining mistakes using Salary

↓

Final Prediction
"""
    )
import streamlit as st
import random
import pandas as pd

st.set_page_config(page_title="AI Career Predictor", page_icon="🚀", layout="wide")

st.title("🚀 AI Career Predictor")
st.subheader("Mathematics Based Career Prediction System")

st.markdown("---")

# ===============================
# SECTION 1: MARKS INPUT
# ===============================

st.header("📚 Enter Your Academic Marks")

math = st.slider("Mathematics Marks", 0, 100, 50)
english = st.slider("English Marks", 0, 100, 50)
physics = st.slider("Physics Marks", 0, 100, 50)
chemistry = st.slider("Chemistry Marks", 0, 100, 50)
biology = st.slider("Biology Marks", 0, 100, 50)

# ===============================
# SECTION 2: INTEREST INPUT
# ===============================

st.header("🎯 Enter Your Interest Level (0 - 10)")

tech_interest = st.slider("Technology Interest", 0, 10, 5)
creative_interest = st.slider("Creative Interest", 0, 10, 5)
medical_interest = st.slider("Medical Interest", 0, 10, 5)

# ===============================
# SECTION 3: MCQ QUESTIONS
# ===============================

st.header("🧠 Career Personality Questions")

motivation = st.radio(
    "What matters most to you in a career?",
    [
        "High salary and growth",
        "Creativity and innovation",
        "Stability and security",
        "Helping people and society",
        "Leadership and influence",
    ],
)

tech_comfort = st.radio(
    "How comfortable are you with learning new technologies?",
    [
        "Very comfortable — I enjoy exploring new tech",
        "Comfortable with guidance",
        "Neutral",
        "Prefer familiar tools only",
    ],
)

task_type = st.radio(
    "Which task would you enjoy the most?",
    [
        "Writing code or automating systems",
        "Designing visuals or user experiences",
        "Analyzing business or financial data",
        "Communicating, teaching, or counseling",
        "Managing projects and teams",
    ],
)

# ===============================
# SECTION 4: MINI QUIZ GAME
# ===============================

st.header("🎮 Mini Logic Quiz")

quiz_score = 0

q1 = st.radio("If f(x) = 2x + 3, what is f(2)?", [5, 7, 9])
if q1 == 7:
    quiz_score += 1

q2 = st.radio("Which subject is most used in AI?", ["History", "Mathematics", "Geography"])
if q2 == "Mathematics":
    quiz_score += 1

q3 = st.radio("Which is a logical operator?", ["AND", "RUN", "PLAY"])
if q3 == "AND":
    quiz_score += 1

st.write("Quiz Score:", quiz_score)

# ===============================
# MATHEMATICAL FUNCTION
# ===============================

def calculate_scores():
    tech_score = (
        0.4 * math
        + 0.3 * physics
        + 5 * tech_interest
        + (10 if motivation == "High salary and growth" else 0)
        + (10 if tech_comfort == "Very comfortable — I enjoy exploring new tech" else 0)
        + (10 if task_type == "Writing code or automating systems" else 0)
        + (5 * quiz_score)
    )

    medical_score = (
        0.4 * biology
        + 0.3 * chemistry
        + 5 * medical_interest
        + (10 if motivation == "Helping people and society" else 0)
        + (10 if task_type == "Communicating, teaching, or counseling" else 0)
    )

    creative_score = (
        0.3 * english
        + 5 * creative_interest
        + (10 if motivation == "Creativity and innovation" else 0)
        + (10 if task_type == "Designing visuals or user experiences" else 0)
    )

    business_score = (
        0.3 * math
        + 0.3 * english
        + (10 if task_type == "Analyzing business or financial data" else 0)
        + (10 if task_type == "Managing projects and teams" else 0)
    )

    return tech_score, medical_score, creative_score, business_score


if st.button("🔍 Predict My Career"):
    tech, medical, creative, business = calculate_scores()

    scores = {
        "Software Engineer / AI Developer": tech,
        "Doctor / Medical Researcher": medical,
        "Designer / Creative Artist": creative,
        "Business Analyst / Manager": business,
    }

    predicted_career = max(scores, key=scores.get)

    st.success(f"🎉 Your Predicted Career Path: {predicted_career}")

    st.subheader("📊 Career Score Breakdown")
    st.write(scores)

    st.balloons()

    # ===============================
    # GRAPH + CONFIDENCE LEVEL ADDED
    # ===============================

    df = pd.DataFrame({
        "Career": list(scores.keys()),
        "Score": list(scores.values())
    })

    st.subheader("📊 Career Prediction Graph")
    st.bar_chart(df.set_index("Career"))

    sorted_scores = sorted(scores.values(), reverse=True)
    highest = sorted_scores[0]
    second_highest = sorted_scores[1]

    confidence = ((highest - second_highest) / highest) * 100

    st.subheader("🎯 Confidence Level")

    if confidence > 40:
        st.success(f"High Confidence: {round(confidence,2)}%")
    elif confidence > 20:
        st.warning(f"Moderate Confidence: {round(confidence,2)}%")
    else:
        st.error(f"Low Confidence: {round(confidence,2)}%")

    st.progress(int(min(confidence, 100)))
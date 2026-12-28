import streamlit as st
import joblib
from pathlib import Path
import numpy as np
import pandas as pd

# Page Configuration
st.set_page_config(
    page_title="AI Healthcare System",
    page_icon="🩺",
    layout="wide"
)
st.markdown("""
<style>

.stApp {
    background-color: #0B1120;
    color: #F1F5F9;
}

[data-testid="stHeader"] {
    background-color: #0B1120;
}

[data-testid="stSidebar"] {
    background-color: #111C30;
    border-right: 1px solid #253552;
}

[data-testid="stMetric"] {
    background: linear-gradient(
        135deg, #16243D, #123B46
    );
    padding: 25px;
    border-radius: 18px;
    border: 1px solid #28566A;
    box-shadow: 0 4px 15px rgba(0,0,0,0.2);
}

[data-testid="stMetricValue"] {
    color: #2DD4BF;
    font-weight: bold;
}

[data-testid="stMetricLabel"] {
    color: #CBD5E1;
}

.stButton > button {
    background: linear-gradient(
        90deg, #047857, #0369A1
    );
    color: white;
    border: none;
    border-radius: 12px;
    padding: 12px 24px;
    font-size: 16px;
    font-weight: bold;
    transition: all 0.3s ease;
}

.stButton > button:hover {
    background: #0F766E;
    color: white;
    transform: translateY(-2px);
}

.st-key-diabetes_form, .st-key-heart_form {
    background-color: #111C30;
    border-radius: 20px;
    padding: 25px;
    border: 1px solid #253552;
}

/* Hide the previous output while typing, even before Enter or blur. */
.stApp:has(:is(.st-key-diabetes_form, .st-key-heart_form) input:focus)
.st-key-prediction_result {
    display: none;
}

.ai-banner {
    background: linear-gradient(
        120deg, #12304B, #075E61
    );
    padding: 32px;
    border-radius: 20px;
    margin-bottom: 25px;
    border: 1px solid #276777;
}

.ai-banner h1 {
    color: white;
    font-size: clamp(26px, 4vw, 42px);
    margin: 0;
}

.ai-banner p {
    color: #D1FAE5;
    font-size: 17px;
    margin-top: 10px;
}

h2, h3 {
    color: #F1F5F9;
}

</style>
""", unsafe_allow_html=True)
# Website Title
st.markdown("""
<div class="ai-banner">

<h1>🩺 AI Healthcare System</h1>

<p>
AI-Based Early Diabetes & Heart Disease
Risk Prediction System
</p>

<p>
Machine Learning | Health Screening | Data Analytics
</p>

</div>
""", unsafe_allow_html=True)

# Model Path
model_path = (
    Path(__file__).resolve().parent.parent
    / "models"
    / "disease_model.joblib"
)

# Load Trained Model
@st.cache_resource
def load_model():
    return joblib.load(model_path)


if model_path.exists():

    bundle = load_model()
    model = bundle["model"]

    st.success("AI Model Connected Successfully!")

else:
    st.error("Model file not found!")
    st.stop()

# Sidebar
st.sidebar.markdown("""
<h2 style="color:#2DD4BF;">
🩺 Health AI
</h2>

<p style="color:#94A3B8;">
Intelligent Healthcare System
</p>
""", unsafe_allow_html=True)

st.sidebar.divider()

st.sidebar.subheader("Navigation")

page = st.sidebar.radio(
    "Select Module",
    [
        "Home",
        "Diabetes Prediction",
        "Heart Disease Prediction",
        "Model Performance"
    ]
)

# Live widgets rerun the page after an edit. Only a valid button click
# renders a result, so there is no old prediction to restore from state.
def measurement(label, minimum=None, *, step=None, fmt=None):
    # Validate in Python so out-of-range edits reach the app as well.
    if step is None:
        step = 1 if isinstance(minimum, int) else 0.01
    value = st.number_input(
        label, value=None, step=step, format=fmt, key=f"{page}_{label}"
    )
    if value is None:
        return None
    if not np.isfinite(value):
        st.error(f"{label} must be a finite number.")
        return None
    if minimum is not None and value < minimum:
        st.error(f"{label} must be at least {minimum}.")
        return None
    return value


def show_result(prediction, score):
    with st.container(key="prediction_result"):
        st.divider()
        st.subheader("Prediction Result")

        if prediction == 1:
            st.warning("Model Prediction: Positive")
        else:
            st.info("Model Prediction: Negative")

        st.metric(
            "Positive Class Model Score",
            f"{score * 100:.2f}%"
        )

        st.progress(float(score))

        st.caption(
            "Educational prediction only. "
            "This score is not a diagnosis or "
            "a validated personal risk estimate."
        )


# Home Page
if page == "Home":

    st.header("Welcome to Health AI")

    st.write(
        "Explore machine learning predictions for "
        "diabetes and heart disease."
    )

    st.subheader("📊 Model Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Diabetes Test Accuracy",
            f"{bundle['diabetes_accuracy'] * 100:.2f}%"
        )

    with col2:
        st.metric(
            "Heart Disease Test Accuracy",
            f"{bundle['heart_accuracy'] * 100:.2f}%"
        )

    with col3:
        st.metric(
            "Total Dataset Records",
            "1,071"
        )

    st.divider()

    st.subheader("Available Prediction Modules")

    col1, col2 = st.columns(2)

    with col1:

        with st.container(border=True):

            st.subheader("🩸 Diabetes Prediction")

            st.write(
                "Analyze 8 medical parameters using "
                "the trained machine learning model."
            )

            st.caption(
                "Glucose • BMI • Insulin • Blood Pressure"
            )

    with col2:

        with st.container(border=True):

            st.subheader("❤️ Heart Disease Prediction")

            st.write(
                "Analyze 13 medical parameters using "
                "the trained machine learning model."
            )

            st.caption(
                "Cholesterol • ECG • Heart Rate • Age"
            )

    st.info(
        "Select a prediction module from the sidebar."
    )

    st.divider()

    st.subheader("How It Works")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### 01")
        st.write("Select Disease Module")

    with col2:
        st.markdown("### 02")
        st.write("Enter Medical Parameters")

    with col3:
        st.markdown("### 03")
        st.write("View AI Prediction")

elif page == "Diabetes Prediction":

    st.header("🩸 Diabetes Prediction")

    st.write("Enter the medical parameters below.")

    with st.container(key="diabetes_form"):

        col1, col2 = st.columns(2)

        with col1:

            pregnancies = measurement("Pregnancies", 0)

            glucose = measurement("Glucose (mg/dL)", 1)

            blood_pressure = measurement("Diastolic Blood Pressure (mmHg)", 1)

            skin = measurement("Skin Thickness (mm)", 1)

        with col2:

            insulin = measurement("Insulin", 1)

            bmi = measurement("BMI", 0.1)

            pedigree = measurement("Diabetes Pedigree Function", 0.0, fmt="%.3f")

            age = measurement("Age (Years)", 1)

        predict = st.button(
            "Predict Diabetes",
            type="primary",
            use_container_width=True
        )

    if predict:

        values = [
            pregnancies, glucose,
            blood_pressure, skin,
            insulin, bmi, pedigree, age
        ]

        if any(v is None for v in values):

            st.warning("Complete all fields and correct any errors before predicting.")

        else:

            data = pd.DataFrame([values],
                columns=bundle["diabetes_columns"]
            )

            processed = bundle[
                "diabetes_preprocessor"
            ].transform(data.drop(columns=["Age"]))

            age_scaled = bundle["age_scaler"].transform(
                np.array([[age]])
            )

            d_size = bundle["d_size"]
            h_size = bundle["h_size"]

            final_input = np.zeros(
                (1, 2 + d_size + h_size)
            )

            final_input[:, 0] = age_scaled.flatten()
            final_input[:, 1] = 0
            final_input[:, 2:2+d_size] = processed

            prediction = model.predict(final_input)[0]

            score = model.predict_proba(
                final_input
            )[0][1]

            show_result(prediction, score)

elif page == "Heart Disease Prediction":

    st.header("❤️ Heart Disease Prediction")

    st.write("Enter the medical parameters below.")

    with st.container(key="heart_form"):

        col1, col2 = st.columns(2)

        with col1:

            age = measurement("Age (Years)", 1)

            sex = st.selectbox(
                "Sex",
                [0, 1],
                format_func=lambda x: {
                    0: "Female",
                    1: "Male"
                }[x],
                index=None
            )

            cp = st.selectbox(
                "Chest Pain Type",
                [1, 2, 3, 4],
                format_func=lambda x: {
                    1: "Typical Angina",
                    2: "Atypical Angina",
                    3: "Non-Anginal Pain",
                    4: "Asymptomatic"
                }[x],
                index=None
            )

            trestbps = measurement("Resting Blood Pressure (mmHg)", 1)

            chol = measurement("Cholesterol (mg/dL)", 1)

            fbs = st.selectbox(
                "Fasting Blood Sugar > 120 mg/dL",
                [0, 1],
                format_func=lambda x: {
                    0: "No",
                    1: "Yes"
                }[x],
                index=None
            )

            restecg = st.selectbox(
                "Resting ECG",
                [0, 1, 2],
                format_func=lambda x: {
                    0: "Normal",
                    1: "ST-T Abnormality",
                    2: "Left Ventricular Hypertrophy"
                }[x],
                index=None
            )

        with col2:

            thalach = measurement("Maximum Heart Rate", 1)

            exang = st.selectbox(
                "Exercise Induced Angina",
                [0, 1],
                format_func=lambda x: {
                    0: "No",
                    1: "Yes"
                }[x],
                index=None
            )

            oldpeak = measurement("Oldpeak (ST Depression)", step=0.1)

            slope = st.selectbox(
                "ST Segment Slope",
                [1, 2, 3],
                format_func=lambda x: {
                    1: "Upsloping",
                    2: "Flat",
                    3: "Downsloping"
                }[x],
                index=None
            )

            ca = st.selectbox(
                "Number of Major Vessels",
                [0, 1, 2, 3],
                index=None
            )

            thal = st.selectbox(
                "Thal Test Result",
                [3, 6, 7],
                format_func=lambda x: {
                    3: "Normal",
                    6: "Fixed Defect",
                    7: "Reversible Defect"
                }[x],
                index=None
            )

        predict_heart = st.button(
            "Predict Heart Disease",
            type="primary",
            use_container_width=True
        )

    if predict_heart:

        values = [
            age, sex, cp, trestbps,
            chol, fbs, restecg, thalach,
            exang, oldpeak, slope, ca, thal
        ]

        if any(v is None for v in values):

            st.warning("Complete all fields and correct any errors before predicting.")

        else:

            data = pd.DataFrame(
                [values],
                columns=bundle["heart_columns"]
            )

            processed = bundle[
                "heart_preprocessor"
            ].transform(data)

            age_scaled = bundle[
                "age_scaler"
            ].transform(np.array([[age]]))

            d_size = bundle["d_size"]
            h_size = bundle["h_size"]

            final_input = np.zeros(
                (1, 2 + d_size + h_size)
            )

            final_input[:, 0] = age_scaled.flatten()
            final_input[:, 1] = 1
            final_input[:, 2+d_size:] = processed

            prediction = model.predict(final_input)[0]

            score = model.predict_proba(
                final_input
            )[0][1]

            show_result(prediction, score)

elif page == "Model Performance":

    st.header("📊 Model Performance Dashboard")

    st.write(
        "Performance evaluation of the trained AI model "
        "on unseen test data."
    )

    performance_path = (
        Path(__file__).resolve().parent.parent
        / "models"
        / "performance.csv"
    )

    if not performance_path.exists():
        st.error("Performance file not found.")
        st.stop()

    results = pd.read_csv(performance_path)

    st.divider()

    # Accuracy Cards
    st.subheader("Model Accuracy")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Diabetes Accuracy",
            f"{bundle['diabetes_accuracy'] * 100:.2f}%"
        )

    with col2:
        st.metric(
            "Heart Disease Accuracy",
            f"{bundle['heart_accuracy'] * 100:.2f}%"
        )

    st.divider()

    # Performance Table
    st.subheader("Performance Comparison")

    performance = results.set_index("Disease") * 100

    st.dataframe(
        performance.style.format("{:.2f}%"),
        use_container_width=True
    )

    st.divider()

    # Comparison Graph
    st.subheader("Performance Comparison Chart")

    st.bar_chart(
        performance.T,
        stack=False
    )

    st.divider()

    # Model Information
    st.subheader("AI Model Information")

    st.write("**Algorithm:** SGD Classifier")

    st.write("**Loss Function:** Logistic Regression")

    st.write("**Training Epochs:** 30")

    st.write("**Training Data:** 80%")

    st.write("**Testing Data:** 20%")

    st.write("**Number of Trained Models:** 1")

    st.write("**Number of Datasets:** 2")

    st.divider()

    # Metrics Explanation
    st.subheader("Evaluation Metrics")

    with st.expander("Accuracy"):
        st.write(
            "Percentage of correctly classified records."
        )

    with st.expander("Precision"):
        st.write(
            "Proportion of predicted positive cases "
            "that are actually positive."
        )

    with st.expander("Recall"):
        st.write(
            "Proportion of actual positive cases "
            "correctly identified by the model."
        )

    with st.expander("F1 Score"):
        st.write(
            "Harmonic mean of precision and recall."
        )

st.divider()

st.caption(
    "Academic project for educational purposes only. "
    "Not a substitute for medical diagnosis."
)

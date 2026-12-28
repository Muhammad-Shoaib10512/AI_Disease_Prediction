import base64
import altair as alt
import streamlit as st
import joblib
from pathlib import Path
import numpy as np
import pandas as pd

st.set_page_config(
    page_title="AI Healthcare System",
    page_icon=":material/cardiology:",
    layout="wide"
)

LOGO_SVG = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
    '<rect width="64" height="64" rx="16" fill="#0E7C86"/>'
    '<path d="M32 51C18 42 12 34 12 26c0-7 5-12 11-12 4 0 7 2 9 6 2-4 5-6 9-6 '
    '6 0 11 5 11 12 0 8-6 16-20 25z" fill="#fff"/>'
    '<path d="M11 32h13l4-9 7 17 5-8h13" fill="none" stroke="#0B3B5C" '
    'stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/></svg>'
)
LOGO = "data:image/svg+xml;base64," + base64.b64encode(LOGO_SVG.encode()).decode()

st.markdown("""
<style>
<<<<<<< HEAD
.stApp { background: #F4F7FB; color: #14263F; }
[data-testid="stHeader"] { background: transparent; }
.block-container { max-width: 1100px; }

[data-testid="stMain"] :is(h1, h2, h3, h4, p, li, label) { color: #14263F; }
[data-testid="stMain"] [data-testid="stCaptionContainer"] { opacity: 1; }
[data-testid="stMain"] [data-testid="stCaptionContainer"] p { color: #52657F; }

.ai-banner {
    display: flex; align-items: center; gap: 24px; flex-wrap: wrap;
    background: linear-gradient(120deg, #0B3B5C, #0E7C86);
    padding: 32px; border-radius: 18px; margin-bottom: 20px;
    box-shadow: 0 14px 30px rgba(11,59,92,.25);
}
.ai-banner img { width: 76px; border-radius: 18px; box-shadow: 0 8px 18px rgba(0,0,0,.3); }
[data-testid="stMain"] .ai-banner h1 { color: #FFFFFF; font-size: clamp(26px, 4vw, 40px); padding: 0; margin: 0; }
[data-testid="stMain"] .ai-banner p { color: #E0F4F4; margin: 8px 0 0; }

[data-testid="stMetric"], .st-key-card_diabetes, .st-key-card_heart,
.st-key-diabetes_form, .st-key-heart_form {
    background: #FFFFFF; border: 1px solid #DCE5F0; border-radius: 16px;
    padding: 22px; box-shadow: 0 8px 22px rgba(20,38,63,.08);
}
[data-testid="stMetric"] { border-top: 4px solid #0E7C86; }
[data-testid="stMetricValue"] { color: #0B3B5C; font-weight: 700; }
[data-testid="stMetricLabel"] p { color: #52657F !important; }
[data-testid="stMetric"], .st-key-card_diabetes, .st-key-card_heart { transition: transform .2s, box-shadow .2s; }
[data-testid="stMetric"]:hover, .st-key-card_diabetes:hover, .st-key-card_heart:hover {
    transform: translateY(-5px); box-shadow: 0 18px 34px rgba(20,38,63,.15);
}

[data-testid="stNumberInputContainer"], div[data-baseweb="select"] > div {
    border: 1px solid #B8C7DA; border-radius: 10px;
=======
/* Hide only the System / Light / Dark theme switcher inside the 3-dots menu */
[data-testid="stMainMenuPopover"] [data-testid="stThemeSwitcher"],
[data-testid="stMainMenuPopover"] ul:first-of-type > li:first-child:has(button[aria-label*="Light"]),
[data-testid="stMainMenuPopover"] div:has(> button[aria-label="System"]):has(> button[aria-label="Light"]) {
    display: none !important;
}

/* Force light theme */
.stApp, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
    background-color: #FFFFFF;
    color: #14263F;
}
[data-testid="stMain"] :is(h1, h2, h3, h4, h5, h6, p, label, span, li) {
    color: #14263F;
}
[data-testid="stHeader"] { background: transparent; }
.block-container { max-width: 1100px; }

.ai-banner {
    display: flex; align-items: center; gap: 24px; flex-wrap: wrap;
    background: linear-gradient(120deg, #0B3B5C, #0E7C86);
    padding: 32px; border-radius: 18px; margin-bottom: 20px;
    box-shadow: 0 14px 30px rgba(11,59,92,.25);
}
.ai-banner img { width: 76px; border-radius: 18px; box-shadow: 0 8px 18px rgba(0,0,0,.3); }
[data-testid="stMain"] .ai-banner h1,
[data-testid="stMain"] .ai-banner h1 span {
    color: #FFFFFF !important;
    font-size: clamp(26px, 4vw, 40px);
    padding: 0;
    margin: 0;
}
[data-testid="stMain"] .ai-banner p { color: #E0F4F4; margin: 8px 0 0; }

[data-testid="stMetric"], .st-key-card_diabetes, .st-key-card_heart,
.st-key-diabetes_form, .st-key-heart_form {
    border-radius: 16px; padding: 22px; box-shadow: 0 8px 22px rgba(20,38,63,.08);
}
[data-testid="stMetricValue"] { font-weight: 700; color: #0B3B5C; }
[data-testid="stMetric"], .st-key-card_diabetes, .st-key-card_heart { transition: transform .2s, box-shadow .2s; }
[data-testid="stMetric"]:hover, .st-key-card_diabetes:hover, .st-key-card_heart:hover {
    transform: translateY(-5px); box-shadow: 0 18px 34px rgba(20,38,63,.15);
}

[data-testid="stNumberInputContainer"], div[data-baseweb="select"] > div {
    background-color: #FFFFFF;
    color: #14263F;
    border: 1px solid #5FAFB8; border-radius: 10px;
}
[data-testid="stNumberInputContainer"] input {
    background-color: #FFFFFF;
    color: #14263F;
>>>>>>> df3b16b (Update theme switcher and banner heading color)
}

.stButton > button {
    background: #0E7C86; border: none; border-radius: 10px; padding: 12px 24px;
    box-shadow: 0 5px 0 #0A5A62;
}
[data-testid="stMain"] .stButton > button p { color: #FFFFFF; font-weight: 700; }
.stButton > button:hover { background: #0B6A73; }
.stButton > button:active { transform: translateY(4px); box-shadow: 0 1px 0 #0A5A62; }

[data-testid="stSidebar"] { background: #0B2A45; }
[data-testid="stSidebar"] :is(h2, h3, p, label, span) { color: #FFFFFF; }
.brand { display: flex; align-items: center; gap: 12px; margin-bottom: 8px; }
.brand img { width: 46px; }
[data-testid="stSidebar"] .brand p { margin: 0; line-height: 1.35; }
[data-testid="stSidebar"] .brand small { color: #A9C3DA; }
[data-testid="stSidebar"] [role="radiogroup"] { gap: 6px; width: 100%; }
[data-testid="stSidebar"] [role="radiogroup"] label {
    width: 100%; margin: 0; padding: 11px 14px; border-radius: 10px; cursor: pointer;
}
[data-testid="stSidebar"] [role="radiogroup"] > div { width: 100%; }
[data-testid="stSidebar"] [data-testid="stRadioOption"] > div > div:first-child:not([data-testid="stMarkdownContainer"]) { display: none; }
[data-testid="stSidebar"] [role="radiogroup"] label:hover { background: #174064; }
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {
    background: #0E7C86; box-shadow: 0 4px 12px rgba(0,0,0,.3);
}

<<<<<<< HEAD
table.perf { width: 100%; border-collapse: collapse; background: #FFFFFF; }
table.perf th { background: #0B3B5C; color: #FFFFFF; }
table.perf th, table.perf td { padding: 12px 16px; border: 1px solid #DCE5F0; text-align: left; }
table.perf tbody th { background: #EAF4F5; color: #14263F; }

[data-testid="stMetric"], .st-key-card_diabetes, .st-key-card_heart,
.st-key-diabetes_form, .st-key-heart_form, [data-testid="stExpander"] details {
    background: #E6F4F6; border: 2px solid #5FAFB8;
}
[data-testid="stMetric"] { border-top: 5px solid #0E7C86; }
[data-testid="stNumberInputContainer"], [data-testid="stNumberInputContainer"] input,
[data-testid="stNumberInputContainer"] button, div[data-baseweb="select"] > div,
[data-testid="stSelectbox"] [role="group"] { background-color: #FFFFFF; }
table.perf tbody td { background: #E6F4F6; }
table.perf th, table.perf td { border: 2px solid #5FAFB8; }

.stApp:has(:is(.st-key-diabetes_form, .st-key-heart_form) input:focus)
.st-key-prediction_result {
    display: none;
}
=======
.table-wrap { overflow-x: auto; }
table.perf { width: 100%; border-collapse: collapse; }
table.perf th { background: #0B3B5C; color: #FFFFFF; }
table.perf th, table.perf td { padding: 12px 16px; text-align: left; }

/* Light mode tint */
[data-testid="stMetric"], .st-key-card_diabetes, .st-key-card_heart,
.st-key-diabetes_form, .st-key-heart_form, [data-testid="stExpander"] details {
    background: #EBF7F8; border: 2px solid #5FAFB8;
}
[data-testid="stMetric"] { border-top: 5px solid #0E7C86; }
table.perf tbody td { background: #EBF7F8; color: #14263F; }
table.perf th, table.perf td { border: 2px solid #5FAFB8; }

/* Only on mouse devices, so results never stay hidden on phones */
@media (hover: hover) {
    .stApp:has(:is(.st-key-diabetes_form, .st-key-heart_form) input:focus)
    .st-key-prediction_result {
        display: none;
    }
}

/* Phone layout */
@media (max-width: 640px) {
    .block-container { padding: 3.5rem 1rem 2rem; }
    .ai-banner { padding: 18px; gap: 14px; }
    .ai-banner img { width: 52px; }
    [data-testid="stMain"] .ai-banner p { font-size: 14px; }
    [data-testid="stMetric"], .st-key-card_diabetes, .st-key-card_heart,
    .st-key-diabetes_form, .st-key-heart_form { padding: 14px; }
    table.perf th, table.perf td { padding: 8px; font-size: 13px; white-space: nowrap; }
}
>>>>>>> df3b16b (Update theme switcher and banner heading color)
</style>
""", unsafe_allow_html=True)

st.markdown(f"""
<div class="ai-banner">
<img src="{LOGO}" alt="Health AI logo">
<div>
<h1>AI Healthcare System</h1>
<p>AI-Based Early Diabetes & Heart Disease Risk Prediction System</p>
<p>Machine Learning | Health Screening | Data Analytics</p>
</div>
</div>
""", unsafe_allow_html=True)

model_path = (
    Path(__file__).resolve().parent.parent
    / "models"
    / "disease_model.joblib"
)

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

st.sidebar.markdown(f"""
<div class="brand">
<img src="{LOGO}" alt="">
<p><b>Health AI</b><br><small>Intelligent Healthcare System</small></p>
</div>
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

def measurement(label, minimum=None, *, step=None, fmt=None):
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


def show_result(prediction, score, disease, urgent_doctor=False):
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

        if urgent_doctor:
            st.error(
                "High-Risk Alert: Immediate medical evaluation is strongly recommended. "
                "Please consult a qualified physician as soon as possible."
            )
        elif prediction == 1:
            if disease == "diabetes":
                st.markdown("**Clinical Recommendations (Diabetes):**")
                st.write("- Reduce intake of refined sugars, simple carbohydrates, and sweetened beverages.")
                st.write("- Engage in at least 30 minutes of moderate physical activity daily.")
                st.write("- Schedule an HbA1c and fasting blood glucose test with a healthcare provider.")
            else:
                st.markdown("**Clinical Recommendations (Heart Disease):**")
                st.write("- Limit dietary sodium, trans fats, and heavily fried or processed foods.")
                st.write("- Consult a cardiologist for a comprehensive blood pressure, lipid panel, and ECG evaluation.")
                st.write("- Avoid tobacco use and manage chronic stress effectively.")
        else:
            st.success(
                "Assessment: The model indicates a low risk based on the provided parameters. "
                "Maintain a balanced diet, regular exercise, and routine preventive checkups."
            )

        st.caption(
            "Educational prediction only. "
            "This score is not a diagnosis or "
            "a validated personal risk estimate."
        )


if page == "Home":

    st.header("Welcome to Health AI")

    st.write(
        "Explore machine learning predictions for "
        "diabetes and heart disease."
    )

    st.subheader("Model Overview")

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

        with st.container(key="card_diabetes"):

            st.subheader("Diabetes Prediction")

            st.write(
                "Analyze 8 medical parameters using "
                "the trained machine learning model."
            )

            st.caption(
                "Glucose • BMI • Insulin • Blood Pressure"
            )

    with col2:

        with st.container(key="card_heart"):

            st.subheader("Heart Disease Prediction")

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

    st.header("Diabetes Prediction")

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

            urgent_doctor = (score >= 0.70) or (glucose >= 200) or (blood_pressure >= 120)
            show_result(prediction, score, "diabetes", urgent_doctor=urgent_doctor)

elif page == "Heart Disease Prediction":

    st.header("Heart Disease Prediction")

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

            urgent_doctor = (score >= 0.70) or (trestbps >= 180) or (oldpeak >= 2.0)
            show_result(prediction, score, "heart", urgent_doctor=urgent_doctor)

elif page == "Model Performance":

    st.header("Model Performance Dashboard")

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

    st.subheader("Performance Comparison")

    performance = results.set_index("Disease") * 100

    table_html = performance.reset_index().to_html(
        index=False,
        float_format=lambda v: f"{v:.2f}%", classes="perf", border=0
    )
    st.markdown(
        f'<div class="table-wrap">{table_html}</div>',
        unsafe_allow_html=True
    )

    st.divider()

    st.subheader("Performance Comparison Chart")

    chart_data = performance.reset_index().melt(
        id_vars="Disease", var_name="Metric", value_name="Score"
    )
    base = alt.Chart(chart_data).encode(
        x=alt.X("Metric:N", sort=None, title=None,
                axis=alt.Axis(labelAngle=0)),
        xOffset="Disease:N",
        y=alt.Y("Score:Q", title="Score (%)",
                scale=alt.Scale(domain=[0, 100])),
        tooltip=["Disease", "Metric", alt.Tooltip("Score:Q", format=".2f")]
    )
    bars = base.mark_bar(cornerRadiusEnd=6).encode(
        color=alt.Color("Disease:N", title=None,
                        scale=alt.Scale(range=["#0B3B5C", "#14A3A8"]),
                        legend=alt.Legend(orient="top"))
    )
    values = base.mark_text(dy=-8, color="#14263F").encode(
        text=alt.Text("Score:Q", format=".1f")
    )
    st.altair_chart(
        (bars + values)
        .properties(height=380, background="#E6F4F6")
        .configure_axis(labelColor="#14263F", titleColor="#14263F",
                        gridColor="#E5ECF4", labelFontSize=13)
        .configure_legend(labelColor="#14263F", labelFontSize=13)
        .configure_view(stroke=None),
        theme=None,
        use_container_width=True
    )

    st.divider()

    st.subheader("AI Model Information")

    st.write("**Algorithm:** SGD Classifier")

    st.write("**Loss Function:** Logistic Regression")

    st.write("**Training Epochs:** 30")

    st.write("**Training Data:** 80%")

    st.write("**Testing Data:** 20%")

    st.write("**Number of Trained Models:** 1")

    st.write("**Number of Datasets:** 2")

    st.divider()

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
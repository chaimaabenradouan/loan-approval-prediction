import streamlit as st
import pandas as pd
import joblib

# =========================
# CONFIG PAGE
# =========================
st.set_page_config(
    page_title="Credit Prediction App",
    page_icon="🏦",
    layout="wide"
)

# =========================
# BACKGROUND CSS
# =========================
# =========================
# BACKGROUND CSS
# =========================
st.markdown("""
    <style>

    .stApp {
        background: linear-gradient(to right, #f8fbff, #eef4ff);
    }

    h1 {
        color: #1f4e79;
        text-align: center;
    }

    h2, h3 {
        color: #1f4e79;
    }

    label {
        color: black !important;
        font-weight: 600;
    }

    .stSelectbox div, .stNumberInput div {
        color: black;
    }

    .stButton>button {
        background-color: #1f77b4;
        color: white;
        border-radius: 10px;
        height: 3em;
        width: 100%;
        font-size: 16px;
        font-weight: bold;
    }

    .stButton>button:hover {
        background-color: #145a86;
    }

    </style>
""", unsafe_allow_html=True)

# =========================
# MODEL
# =========================
model = joblib.load("knn_model.pkl")

# =========================
# HEADER
# =========================
st.title("Loan Approval Prediction System")
st.write("Predict whether a customer is eligible for a loan")

# =========================
# LAYOUT (2 COLONNES PRO)
# =========================
col1, col2 = st.columns(2)

with col1:
    st.subheader("Customer Information")

    Gender = st.selectbox("Gender", ["Male", "Female"])
    Married = st.selectbox("Married", ["Yes", "No"])
    Dependents = st.selectbox("Dependents", ["0", "1", "2", "3+"])
    Education = st.selectbox("Education", ["Graduate", "Not Graduate"])
    Self_Employed = st.selectbox("Self Employed", ["Yes", "No"])
    Property_Area = st.selectbox("Property Area", ["Urban", "Semiurban", "Rural"])

with col2:
    st.subheader("Financial Information")

    ApplicantIncome = st.number_input("Applicant Income", min_value=0)
    CoapplicantIncome = st.number_input("Coapplicant Income", min_value=0.0)
    LoanAmount = st.number_input("Loan Amount", min_value=0.0)
    Loan_Amount_Term = st.number_input("Loan Amount Term", min_value=0.0)
    Credit_History = st.selectbox("Credit History", [1.0, 0.0])

# =========================
# BUTTON CENTER
# =========================
st.markdown("---")

if st.button("Predict Loan Status"):

    input_data = pd.DataFrame([[
        Gender,
        Married,
        Dependents,
        Education,
        Self_Employed,
        ApplicantIncome,
        CoapplicantIncome,
        LoanAmount,
        Loan_Amount_Term,
        Credit_History,
        Property_Area
    ]], columns=[
        "Gender",
        "Married",
        "Dependents",
        "Education",
        "Self_Employed",
        "ApplicantIncome",
        "CoapplicantIncome",
        "LoanAmount",
        "Loan_Amount_Term",
        "Credit_History",
        "Property_Area"
    ])

    prediction = model.predict(input_data)[0]
    proba = model.predict_proba(input_data)[0][1]

    st.markdown("---")

    if prediction == "Y":
        st.success("Loan Approved")
        st.write("Approval Probability:", round(proba, 2))
    else:
        st.error("Loan Rejected")
        st.write("Approval Probability:", round(proba, 2))

import streamlit as st
import pandas as pd
import numpy as np
import joblib

# Load saved model and preprocessing files
model = joblib.load("fraud_detection_model.pkl")
model_columns = joblib.load("model_columns.pkl")
fraud_threshold = joblib.load("fraud_threshold.pkl")
scaler = joblib.load("scaler.pkl")

# Page configuration
st.set_page_config(
    page_title="Financial Fraud Detection",
    page_icon="💳",
    layout="wide"
)

# Application title
st.title("Financial Fraud Detection System")

st.subheader("AI-Powered Transaction Risk Analysis")

st.markdown(
    "Analyze financial transactions, identify suspicious activity, "
    "and assess potential fraud risk using Machine Learning."
)

st.info(
    "Enter the transaction details below to evaluate its fraud probability "
    "and risk category."
)



st.header("Enter Transaction Details")

col1, col2 = st.columns(2)

with col1:
    step = st.number_input("Transaction Step", min_value=1, value=1)
    amount = st.number_input("Transaction Amount", min_value=0.0, value=1000.0)
    oldbalanceOrg = st.number_input("Original Balance Before", min_value=0.0, value=5000.0)
    newbalanceOrig = st.number_input("Original Balance After", min_value=0.0, value=4000.0)

with col2:
    oldbalanceDest = st.number_input("Destination Balance Before", min_value=0.0, value=2000.0)
    newbalanceDest = st.number_input("Destination Balance After", min_value=0.0, value=3000.0)

transaction_type = st.selectbox(
    "Transaction Type",
    ["CASH_IN", "CASH_OUT", "DEBIT", "PAYMENT", "TRANSFER"]
)



# Create input dictionary
input_data = {
    "step": step,
    "amount": amount,
    "oldbalanceOrg": oldbalanceOrg,
    "newbalanceOrig": newbalanceOrig,
    "oldbalanceDest": oldbalanceDest,
    "newbalanceDest": newbalanceDest,
    "type_CASH_IN": 0,
    "type_CASH_OUT": 0,
    "type_DEBIT": 0,
    "type_PAYMENT": 0,
    "type_TRANSFER": 0
}

# Set selected transaction type to 1
input_data["type_" + transaction_type] = 1

# Convert dictionary into DataFrame
input_df = pd.DataFrame([input_data])

# Ensure correct feature order
input_df = input_df[model_columns]

numerical_cols = [
    "step", "amount", "oldbalanceOrg",
    "newbalanceOrig", "oldbalanceDest", "newbalanceDest"
]

input_df[numerical_cols] = scaler.transform(input_df[numerical_cols])



st.divider()

if st.button("Predict Fraud", type="primary"):

    # Generate fraud probability
    fraud_probability = model.predict_proba(input_df)[0][1]

    # Convert probability into risk score
    risk_score = round(fraud_probability * 100, 2)

    # Predict transaction status
    prediction = 1 if fraud_probability >= fraud_threshold else 0

    # Assign risk category
    if risk_score <= 30:
        risk_category = "Low Risk"
    elif risk_score <= 70:
        risk_category = "Medium Risk"
    else:
        risk_category = "High Risk"



    # Transaction summary
    st.subheader("Transaction Summary")

    summary_data = {
        "Field": [
            "Transaction Type",
            "Transaction Amount",
            "Transaction Step",
            "Original Balance Before",
            "Original Balance After",
            "Destination Balance Before",
            "Destination Balance After"
        ],
        "Value": [
            transaction_type,
            f"{amount:,.2f}",
            step,
            f"{oldbalanceOrg:,.2f}",
            f"{newbalanceOrig:,.2f}",
            f"{oldbalanceDest:,.2f}",
            f"{newbalanceDest:,.2f}"
        ]
    }

    st.table(pd.DataFrame(summary_data))

    # Display results
    st.subheader("Prediction Results")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Fraud Probability", f"{fraud_probability * 100:.2f}%")

    with col2:
        st.metric("Risk Score", f"{risk_score}/100")

    with col3:
        st.metric("Risk Category", risk_category)

    if prediction == 1:
        st.error("⚠️ Transaction flagged as potentially FRAUDULENT")
    else:
        st.success("Transaction classified as GENUINE")

    st.progress(float(fraud_probability))

    st.caption(
        "Predictions are machine-learning estimates and should not be "
        "treated as confirmation of fraud."
    )



st.divider()

st.subheader("Important Disclaimer")

st.caption(
    "This application uses a machine-learning model trained on a "
    "simulated financial transaction dataset. Predictions represent "
    "estimated fraud risk and are not confirmed fraud findings. "
    "Actual financial decisions should involve additional verification."
)

st.caption("Financial Fraud Detection System | Machine Learning Project")



# Financial Fraud Detection & Risk Scoring System

## Project Overview
A Machine Learning project that identifies potentially fraudulent
financial transactions and assigns risk scores to prioritize suspicious
transactions for investigation.

## Objectives
- Detect fraudulent financial transactions.
- Handle highly imbalanced transaction data.
- Compare Logistic Regression and Random Forest.
- Evaluate models using Precision, Recall and F1-score.
- Generate risk scores from 0 to 100.
- Classify transactions into Low, Medium and High Risk.
- Deploy the model using Streamlit.

## Dataset
PaySim Financial Transactions Dataset.

- Original records: 6,362,620
- Original features: 11
- Target column: isFraud
- Fraud transactions are highly underrepresented.

Note: PaySim is a synthetic financial transaction dataset.

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Streamlit
- Joblib

## Machine Learning Models
1. Logistic Regression - Baseline model
2. Random Forest Classifier - Final selected model

## Final Random Forest Performance

Test evaluation using a probability threshold of 0.3.

| Metric | Fraud Class |
|---|---:|
| Precision | 93% |
| Recall | 84% |
| F1-score | 89% |

### Confusion Matrix

| | Predicted Genuine | Predicted Fraud |
|---|---:|---:|
| Actual Genuine | 1,270,679 | 98 |
| Actual Fraud | 259 | 1,380 |

## Risk Scoring
Fraud probabilities are converted into risk scores between 0 and 100.

- 0-30: Low Risk
- 31-70: Medium Risk
- 71-100: High Risk

## Streamlit Application
- Enter transaction details.
- Select transaction type.
- View fraud probability.
- View risk score and category.
- Receive Fraud or Genuine prediction.
- Review transaction details.

## Run Locally

Install dependencies:

pip install -r requirements.txt

Run the application:

streamlit run app.py

## Disclaimer
This project uses a synthetic dataset for educational and portfolio
purposes. Predictions are machine-learning estimates, not confirmed
fraud findings.

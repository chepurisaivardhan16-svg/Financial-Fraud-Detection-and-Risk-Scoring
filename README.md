
# Financial Fraud Detection and Risk Scoring System

An end-to-end Machine Learning project that detects potentially fraudulent financial transactions, estimates fraud risk, and presents insights through an interactive Streamlit application and Power BI dashboard.

## Project Overview

Financial fraud detection is a challenging classification problem because fraudulent transactions represent a very small proportion of all transactions.

This project uses Machine Learning to identify suspicious transactions and assign risk scores to help support fraud monitoring and risk assessment.

## Objectives

- Analyze financial transaction patterns.
- Perform data cleaning and exploratory data analysis.
- Build and evaluate Machine Learning classification models.
- Address severe class imbalance.
- Predict fraudulent transactions.
- Assign transaction risk scores and categories.
- Develop an interactive Streamlit application.
- Create a Power BI dashboard for business insights.

## Dataset

- Dataset: PaySim Synthetic Financial Dataset
- Original records: 6,362,620
- Records after duplicate removal: 6,362,077
- Fraudulent transactions: 8,197
- Genuine transactions: 6,353,880

The dataset contains synthetic financial transaction records.

## Technologies Used

- Python
- Pandas, NumPy
- Matplotlib, Seaborn
- Scikit-learn
- Random Forest
- Logistic Regression
- Streamlit
- Power BI
- Jupyter Notebook

## Machine Learning Workflow

1. Data loading and exploration
2. Data cleaning and duplicate removal
3. Exploratory Data Analysis
4. Feature selection and preprocessing
5. Handling class imbalance
6. Logistic Regression baseline model
7. Random Forest classification
8. Threshold selection
9. Model evaluation
10. Fraud probability and risk scoring
11. Streamlit deployment

## Model Performance

The final model is a Random Forest classifier with a classification threshold of 0.30.

| Metric | Result |
|---|---:|
| Accuracy | 99.97% |
| Precision | 93.37% |
| Recall | 84.20% |
| F1-Score | 88.55% |

### Confusion Matrix

| | Predicted Genuine | Predicted Fraud |
|---|---:|---:|
| Actual Genuine | 1,270,679 | 98 |
| Actual Fraud | 259 | 1,380 |

The model successfully detected 1,380 fraudulent transactions in the held-out test set.

## Risk Scoring System

Each transaction receives a fraud risk score between 0 and 100 based on its predicted fraud probability.

| Risk Score | Category |
|---|---|
| 0–30 | Low Risk |
| 31–70 | Medium Risk |
| 71–100 | High Risk |

These categories are intended to support transaction review. A high-risk prediction does not automatically confirm fraud.

## Streamlit Application

The interactive application allows users to enter transaction details and receive:

- Fraud or genuine prediction
- Fraud probability
- Transaction risk score
- Risk category

### Run Locally

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the application:

```bash
streamlit run app.py
```

## Power BI Dashboard

The Power BI dashboard contains three analytical pages:

1. Fraud Overview
2. Transaction Analysis
3. Risk Analysis

Dashboard screenshots are available in the `screenshots` folder.

The dashboard analyzes the full transaction dataset and evaluates model predictions on the held-out test dataset.

## Repository Structure

```text
Financial-Fraud-Detection-and-Risk-Scoring/
│
├── screenshots/
│   ├── fraud_overview.png
│   ├── transaction_analysis.png
│   └── risk_analysis.png
│
├── app.py
├── fraud_detection_model.pkl
├── fraud_threshold.pkl
├── model_columns.pkl
├── scaler.pkl
├── requirements.txt
├── README.md
└── .gitignore
```

## Key Learning Outcomes

- Working with highly imbalanced datasets
- Feature engineering and preprocessing
- Classification model development
- Precision, recall and F1-score evaluation
- Classification threshold optimization
- Probability-based risk scoring
- Building interactive Machine Learning applications
- Creating business intelligence dashboards

## Disclaimer

This project is developed for educational and portfolio purposes using a synthetic dataset. Predictions are experimental and should not be treated as confirmed financial fraud or used as the sole basis for real financial decisions.

# Customer Churn Prediction

## Objective
Build a machine-learning model to identify customers at high risk of attrition and translate the model into retention actions.

## Tools
- Python
- Pandas
- Scikit-learn
- SQL (optional extension)

## Dataset
`data/customer_churn.csv` contains 5,000 customer records.

## Model
A Random Forest classifier is trained with:
- One-hot encoding for categorical variables
- Standardization for numerical variables
- Stratified 80/20 train-test split
- Class balancing

## Model results
- Accuracy: 76.00%
- ROC-AUC: 0.761
- Test churn rate: 24.10%

## Deliverables
- `data/customer_churn.csv` - source data
- `data/high_risk_customers.csv` - top 1,000 customers ranked by predicted churn probability
- `reports/feature_importance.csv` - model feature importance
- `reports/churn_by_contract.csv` - churn comparison by contract
- `src/churn_model.py` - reproducible training script

## Business recommendations
1. Prioritize high-risk month-to-month customers for retention offers.
2. Contact high-risk customers with high monthly charges before renewal.
3. Promote annual/two-year plans with transparent incentives.
4. Use targeted support outreach for customers without technical support.
5. Monitor electronic-check customers as a potentially higher-risk group.

## GitHub presentation
Add screenshots of the model results and a small dashboard/report to the repository README.

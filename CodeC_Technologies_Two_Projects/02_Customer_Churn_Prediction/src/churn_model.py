import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, roc_auc_score, accuracy_score

df = pd.read_csv("data/customer_churn.csv")
X = df.drop(columns=["Customer_ID","Churn"])
y = (df["Churn"]=="Yes").astype(int)

cat = X.select_dtypes(include="object").columns
num = X.select_dtypes(exclude="object").columns
pre = ColumnTransformer([
    ("cat", OneHotEncoder(handle_unknown="ignore"), cat),
    ("num", StandardScaler(), num)
])

model = RandomForestClassifier(
    n_estimators=300, random_state=42,
    class_weight="balanced", min_samples_leaf=3
)
pipe = Pipeline([("pre",pre),("model",model)])

X_train,X_test,y_train,y_test = train_test_split(
    X,y,test_size=0.20,stratify=y,random_state=42
)
pipe.fit(X_train,y_train)
pred = pipe.predict(X_test)
proba = pipe.predict_proba(X_test)[:,1]

print("Accuracy:", accuracy_score(y_test,pred))
print("ROC-AUC:", roc_auc_score(y_test,proba))
print(classification_report(y_test,pred))

scored = df.copy()
scored["Churn_Probability"] = pipe.predict_proba(X)[:,1]
scored["Risk_Level"] = pd.cut(
    scored["Churn_Probability"],
    [-0.01,0.35,0.65,1],
    labels=["Low","Medium","High"]
)
scored.sort_values("Churn_Probability",ascending=False).head(1000).to_csv(
    "data/high_risk_customers.csv", index=False
)

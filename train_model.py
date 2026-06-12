import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
from sklearn.metrics import r2_score, accuracy_score

df = pd.read_csv("ds_salaries.csv")

features = [
    "work_year","experience_level","employment_type",
    "job_title","employee_residence","remote_ratio",
    "company_location","company_size"
]

X = df[features]
y_reg = df["salary_in_usd"]

# Salary level
def label(x):
    if x < 80000: return "Low"
    elif x < 140000: return "Medium"
    elif x < 200000: return "High"
    else: return "Very High"

y_cls = df["salary_in_usd"].apply(label)

cat_features = features[1:]

preprocessor = ColumnTransformer([
    ("cat", OneHotEncoder(handle_unknown="ignore"), cat_features)
])

# ================= REGRESSION =================
X_train, X_test, y_train, y_test = train_test_split(X, y_reg, test_size=0.2, random_state=42)

reg_model = Pipeline([
    ("prep", preprocessor),
    ("model", RandomForestRegressor(n_estimators=200, random_state=42))
])

reg_model.fit(X_train, y_train)
print("Regression R2:", r2_score(y_test, reg_model.predict(X_test)))

joblib.dump(reg_model, "reg_model.pkl")

# ================= CLASSIFICATION =================
X_train, X_test, y_train, y_test = train_test_split(X, y_cls, test_size=0.2, random_state=42)

cls_model = Pipeline([
    ("prep", preprocessor),
    ("model", RandomForestClassifier(n_estimators=200, random_state=42))
])

cls_model.fit(X_train, y_train)
print("Classification Accuracy:", accuracy_score(y_test, cls_model.predict(X_test)))

joblib.dump(cls_model, "cls_model.pkl")

print("Models saved successfully")
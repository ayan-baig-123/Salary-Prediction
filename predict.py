import joblib
import pandas as pd

reg_model = joblib.load("reg_model.pkl")
cls_model = joblib.load("cls_model.pkl")

USD_TO_PKR = 280

def predict(data_dict):

    df = pd.DataFrame([data_dict])

    salary = reg_model.predict(df)[0]
    level = cls_model.predict(df)[0]

    return {
        "usd": salary,
        "pkr": salary * USD_TO_PKR,
        "level": level
    }
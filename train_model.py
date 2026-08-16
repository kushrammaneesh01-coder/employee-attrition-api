import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, classification_report


data = {
    "age": [
        22, 25, 28, 35, 40,
        45, 30, 26, 38, 50,
        24, 31, 29, 42, 27,
        36, 33, 23, 48, 39
    ],

    "salary": [
        25000, 30000, 45000, 60000, 70000,
        80000, 50000, 28000, 65000, 90000,
        32000, 52000, 47000, 75000, 35000,
        62000, 55000, 27000, 85000, 68000
    ],

    "years_at_company": [
        1, 1, 2, 8, 10,
        12, 5, 2, 7, 15,
        1, 4, 3, 9, 2,
        6, 5, 1, 11, 8
    ],

    "job_satisfaction": [
        2, 2, 3, 4, 5,
        5, 4, 2, 4, 5,
        1, 3, 2, 4, 2,
        3, 4, 1, 5, 3
    ],

    "overtime": [
        1, 1, 0, 0, 0,
        0, 1, 1, 0, 0,
        1, 0, 1, 0, 1,
        0, 1, 1, 0, 0
    ],

    "attrition": [
        1, 1, 0, 0, 0,
        0, 1, 1, 0, 0,
        1, 0, 1, 0, 1,
        0, 0, 1, 0, 0
    ]
}


df = pd.DataFrame(data)


features = [
    "age",
    "salary",
    "years_at_company",
    "job_satisfaction",
    "overtime"
]


X = df[features]
y = df["attrition"]


X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)


model = Pipeline([
    ("scaler", StandardScaler()),
    ("classifier", LogisticRegression(
        random_state=42,
        max_iter=1000
    ))
])


model.fit(X_train, y_train)


predictions = model.predict(X_test)

accuracy = accuracy_score(
    y_test,
    predictions
)

print("Accuracy:", accuracy)

print("\nClassification Report:")
print(
    classification_report(
        y_test,
        predictions,
        zero_division=0
    )
)


joblib.dump(
    model,
    "attrition_model.pkl"
)

print("\nModel saved successfully!")
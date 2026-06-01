# def predict_health(glucose, haemoglobin, cholesterol):

#     if glucose > 140 and cholesterol > 240:
#         return "High risk of diabetes and cardiovascular disease."

#     elif glucose > 140:
#         return "Possible diabetes risk."

#     elif cholesterol > 240:
#         return "Possible heart disease risk."

#     elif haemoglobin < 12:
#         return "Possible anemia risk."

#     else:
#         return "Blood parameters appear within normal range."

import pandas as pd
from sklearn.tree import DecisionTreeClassifier

df = pd.read_csv("health_data.csv")

X = df[
    [
        "glucose",
        "haemoglobin",
        "cholesterol"
    ]
]

y = df["risk"]

model = DecisionTreeClassifier(
    random_state=42
)

model.fit(X, y)


def predict_health(
    glucose,
    haemoglobin,
    cholesterol
):

    prediction = model.predict(
        [[
            glucose,
            haemoglobin,
            cholesterol
        ]]
    )

    return prediction[0]

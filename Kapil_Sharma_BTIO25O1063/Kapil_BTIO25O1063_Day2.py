import pandas as pd

data = pd.DataFrame({
    "Patient ID": ["P101", "P102", "P103", "P104", "P105", "P102"],
    "Age": [52, 67, 31, 29, 61, 67],
    "BMI": [26.4, 30.8, 24.1, 21.8, 32.5, 30.8],
    "Condition": ["Hypertensive", "Hypertensive", "Normal", "Normal", "Hypertensive", "Hypertensive"],
    "Morning HR": [78, 88, 70, 66, 92, 88],
    "Evening HR": [82, 91, 72, 68, 95, 91]
})

data.info()
print(data["Condition"].value_counts())

data = data.drop_duplicates()

data.loc[data["Age"] > 120, "Age"] = None
data["Age"] = data["Age"].fillna(data["Age"].median())

tidy = data.melt(
    id_vars=["Patient ID", "Age", "BMI", "Condition"],
    value_vars=["Morning HR", "Evening HR"],
    var_name="Time",
    value_name="Heart Rate"
)

summary = data.groupby("Condition")[["Age", "BMI", "Morning HR", "Evening HR"]].mean()

print(summary.round(1))

tidy.to_csv("clean_patient_data.csv", index=False)

print("Data cleaned successfully!")

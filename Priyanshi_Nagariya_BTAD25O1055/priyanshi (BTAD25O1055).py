import pandas as pd
import numpy as np

# 1. Messy EHR Data (with duplicate, impossible age, and wide BP columns)
ehr_raw = pd.DataFrame({
    "patient_id": ["P01", "P02", "P03", "P04", "P05", "P02"],
    "age": [45, 62, 245, 34, 58, 62],
    "bmi": [27.1, 31.4, 29.0, 22.5, 33.2, 31.4],
    "diagnosis": ["Diabetic", "Diabetic", "Healthy", "Healthy", "Diabetic", "Diabetic"],
    "day1_bp": [130, 145, 118, 115, 150, 145],
    "day2_bp": [128, 142, 120, 116, 148, 142]
})

# 2. Lab Data (with missing glucose value)
lab_raw = pd.DataFrame({
    "patient_id": ["P01", "P02", "P03", "P04", "P05"],
    "glucose": [155.0, np.nan, 95.0, 88.0, 410.0]
})

ehr_raw.to_csv("hospital_ehr.csv", index=False)
lab_raw.to_csv("hospital_lab.csv", index=False)
print("Files created! Now start cleaning.")

import pandas as pd

# 1. Load & Inspect
ehr = pd.read_csv("hospital_ehr.csv")
lab = pd.read_csv("hospital_lab.csv")

ehr.info()
lab.info()
print(ehr["diagnosis"].value_counts(normalize=True))

# 2. Remove Duplicates & Fix Impossible Age
ehr = ehr.drop_duplicates()

ehr.loc[ehr["age"] > 120, "age"] = None
ehr["age"] = ehr["age"].fillna(ehr["age"].median())

# 3. Fill Missing Glucose & Merge Tables
lab["glucose"] = lab["glucose"].fillna(lab["glucose"].median())
data = pd.merge(ehr, lab, on="patient_id")

# 4. Convert BP Columns to Tidy Format
tidy_data = data.melt(
    id_vars=["patient_id", "age", "bmi", "diagnosis", "glucose"],
    value_vars=["day1_bp", "day2_bp"],
    var_name="day",
    value_name="bp"
)

# 5. Print Summary & Save Clean File
summary = data.groupby("diagnosis")[["age", "bmi", "glucose"]].mean().round(1)
print(summary)

tidy_data.to_csv("clean_clinical_data.csv", index=False)


import pandas as pd

data = {
    "Patient ID": ["P101", "P102", "P103", "P104", "P105", "P102"],
    "Age": [52, 67, 310, 29, 61, 67],
    "BMI": [26.4, 30.8, 24.1, 21.8, 32.5, 30.8],
    "Condition": [
        "Hypertensive",
        "Hypertensive",
        "Normal",
        "Normal",
        "Hypertensive",
        "Hypertensive"
    ],
    "Morning HR": [78, 88, 70, 66, 92, 88],
    "Evening HR": [82, 91, 72, 68, 95, 91]
}

df = pd.DataFrame(data)

print(df)


df.to_csv("patient_data.csv", index=False)
df = pd.read_csv("patient_data.csv")
print(df)
df.info()
print(df["Age"].value_counts(normalize=True))
# 2. Remove Duplicates & Fix Impossible Age
ehr = ehr.drop_duplicates()

df.loc[df["Age"] > 120, "Age"] = None
df["Age"] = df["Age"].fillna(df["Age"].median())

print(df)



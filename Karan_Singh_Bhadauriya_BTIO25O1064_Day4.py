import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import (
    train_test_split, StratifiedKFold, cross_validate)
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_selection import SelectFromModel
from sklearn.metrics import (accuracy_score, precision_score,
    recall_score, f1_score, confusion_matrix,
    classification_report, roc_auc_score)

import pandas as pd

# Load the correct gallstone clinical dataset from the uploaded workspace files
filename = "dataset-uci.csv"
raw_df = pd.read_csv(filename)

print("File:", filename)
display(raw_df.head(20))

print("Shape:", raw_df.shape)
print("Columns:", raw_df.columns.tolist())

raw_df.info()

display(raw_df.head())
display(raw_df.describe())

df = raw_df.copy()
df.columns = df.columns.str.strip()
assert df.columns.is_unique

target = "Gallstone Status"
assert target in df.columns
print("Missing values:\n", df.isna().sum())
print("Exact duplicate rows:", df.duplicated().sum())

df = df.apply(pd.to_numeric, errors="raise")
assert df[target].notna().all()
assert set(df[target].unique()) == {0, 1}
# Only remove duplicates if verified to be erroneous.
df = df.drop_duplicates()

X = df.drop(columns=[target])
y = df[target].map({0: 1, 1: 0})

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20,
    random_state=42, stratify=y
)

print("Training:", X_train.shape)
print("Testing:", X_test.shape)
print("Training class counts:\n", y_train.value_counts())

train_df = X_train.assign(**{target: y_train})

sns.countplot(data=train_df, x=target)
plt.xticks([0, 1], ["Absent", "Present"])
plt.title("Training class distribution")
plt.show()

sns.histplot(data=train_df, x="Age", kde=True)
plt.title("Age distribution")
plt.show()

sns.boxplot(data=train_df, x=target, y="Age")
plt.xticks([0, 1], ["Absent", "Present"])
plt.show()


plt.figure(figsize=(18, 14))
sns.heatmap(
    train_df.corr(numeric_only=True),
    cmap="coolwarm", center=0,
    vmin=-1, vmax=1
)
plt.title("Training feature correlations")
plt.tight_layout()
plt.show()

plt.figure(figsize=(18, 14))
sns.heatmap(
    train_df.corr(numeric_only=True),
    cmap="coolwarm", center=0,
    vmin=-1, vmax=1
)
plt.title("Training feature correlations")
plt.tight_layout()
plt.show()

plt.figure(figsize=(18, 14))
sns.heatmap(
    train_df.corr(numeric_only=True),
    cmap="coolwarm", center=0,
    vmin=-1, vmax=1
)
plt.title("Training feature correlations")
plt.tight_layout()
plt.show()

def make_pipeline(model, scale=False):
    steps = [("imputer", SimpleImputer(strategy="median"))]
    if scale:
        steps.append(("scaler", StandardScaler()))
    steps.append(("model", model))
    return Pipeline(steps)

models = {
    "Logistic Regression": make_pipeline(
        LogisticRegression(max_iter=2000), scale=True),
    "Decision Tree": make_pipeline(
        DecisionTreeClassifier(max_depth=5, random_state=42)),
    "Random Forest": make_pipeline(RandomForestClassifier(
        n_estimators=100, max_depth=6, random_state=42))
}


cv = StratifiedKFold(n_splits=5, shuffle=True,
                     random_state=42)
scoring = {"Accuracy": "accuracy", "Precision": "precision",
           "Recall": "recall", "F1": "f1", "AUC": "roc_auc"}

def evaluate_cv(name, pipeline):
    scores = cross_validate(pipeline, X_train, y_train,
                            cv=cv, scoring=scoring)
    return {"Model": name, **{
        metric: scores["test_" + metric].mean()
        for metric in scoring},
        "F1 SD": scores["test_F1"].std()}

results = pd.DataFrame([evaluate_cv(n, p)
                        for n, p in models.items()])
display(results.sort_values("F1", ascending=False))

results.set_index("Model")[
    ["Accuracy", "Precision", "Recall", "F1"]
].plot(kind="bar", figsize=(11, 5))

plt.ylim(0, 1.05)
plt.ylabel("Mean validation score")
plt.xticks(rotation=0)
plt.title("Model comparison (5-fold CV)")
plt.tight_layout()
plt.show()

rf = models["Random Forest"]
rf.fit(X_train, y_train)

feature_names = rf.named_steps["imputer"].get_feature_names_out()
importance = pd.Series(
    rf.named_steps["model"].feature_importances_,
    index=feature_names
).sort_values(ascending=False)

display(importance.head(10))
importance.head(10).sort_values().plot(kind="barh")
plt.title("Top 10 training feature importances")
plt.show()

for k in [5, 10, 15, 20]:
    if k > X_train.shape[1]:
        continue
    name = f"RF top {k}"
    models[name] = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("selection", SelectFromModel(
            RandomForestClassifier(n_estimators=100,
                                   random_state=42),
            threshold=-np.inf, max_features=k)),
        ("model", RandomForestClassifier(n_estimators=100,
                               max_depth=6, random_state=42))
    ])
    results = pd.concat([results, pd.DataFrame([
        evaluate_cv(name, models[name])])], ignore_index=True)
display(results.sort_values("F1", ascending=False))

best_row = results.sort_values("F1", ascending=False).iloc[0]
best_name = best_row["Model"]
best_model = models[best_name]

best_model.fit(X_train, y_train)

print("Selected model:", best_name)
print("Mean validation F1:", round(best_row["F1"], 3))

# Only now use the held-out test set.
y_pred = best_model.predict(X_test)
y_score = best_model.predict_proba(X_test)[:, 1]


best_row = results.sort_values("F1", ascending=False).iloc[0]
best_name = best_row["Model"]
best_model = models[best_name]

best_model.fit(X_train, y_train)

print("Selected model:", best_name)
print("Mean validation F1:", round(best_row["F1"], 3))

# Only now use the held-out test set.
y_pred = best_model.predict(X_test)
y_score = best_model.predict_proba(X_test)[:, 1]


cm = confusion_matrix(y_test, y_pred)

sns.heatmap(cm, annot=True, fmt="d", cmap="Blues",
            xticklabels=["Absent", "Present"],
            yticklabels=["Absent", "Present"])
plt.xlabel("Predicted class")
plt.ylabel("Actual class")
plt.title(f"Confusion matrix: {best_name}")
plt.show()

patient = X_test.iloc[[0]]
display(patient)

prediction = best_model.predict(patient)[0]
score = best_model.predict_proba(patient)[0, 1]

print("Model classification:",
      "Present" if prediction == 1 else "Absent")
print("Model score:", round(score, 3))
print("Actual status:",
      "Present" if y_test.iloc[0] == 1 else "Absent")


patient = X_test.iloc[[0]]
display(patient)

prediction = best_model.predict(patient)[0]
score = best_model.predict_proba(patient)[0, 1]

print("Model classification:",
      "Present" if prediction == 1 else "Absent")
print("Model score:", round(score, 3))
print("Actual status:",
      "Present" if y_test.iloc[0] == 1 else "Absent")


import joblib

joblib.dump(best_model, "gallstone_model.pkl")
files.download("gallstone_model.pkl")

# Reload the trusted file we just created
loaded_model = joblib.load("gallstone_model.pkl")
print(loaded_model.predict(patient))

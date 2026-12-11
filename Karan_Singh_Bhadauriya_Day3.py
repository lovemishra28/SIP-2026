import pandas as pd
from google.colab import files
uploaded = files.upload()
df = pd.read_csv("StudentsPerformance.csv")
df.head()
#First 5 records
display(df.head())

# Last 5 records
display(df.tail())

# Number of rows and columns
print("Shape:", df.shape)

# Column names
print("Columns:", df.columns.tolist())
df.info()

print("\nMissing Values:")
print(df.isnull().sum())
marks = df["math score"]

print(marks)
# Mean
print("Mean:", marks.mean())

# Median
print("Median:", marks.median())

# Mode
print("Mode:", marks.mode().tolist())
# Minimum and Maximum
print("Minimum:", marks.min())
print("Maximum:", marks.max())

# Range
print("Range:", marks.max() - marks.min())

# Variance
print("Variance:", marks.var())

# Standard Deviation
print("Standard Deviation:", marks.std())
q1 = marks.quantile(0.25)
q2 = marks.quantile(0.50)
q3 = marks.quantile(0.75)

print("Q1:", q1)
print("Q2:", q2)
print("Q3:", q3)

print("Interquartile Range:", q3 - q1)
df.describe()
import matplotlib.pyplot as plt

plt.hist(marks, bins=10, edgecolor="black")

plt.title("Distribution of Math Scores")
plt.xlabel("Math Score")
plt.ylabel("Number of Students")

plt.show()
plt.boxplot(marks)

plt.title("Math Score Distribution")
plt.ylabel("Math Score")

plt.show()
subjects = df[["math score", "reading score", "writing score"]]

subjects.mean().plot(kind="bar", edgecolor="black")

plt.title("Average Scores by Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Score")
plt.xticks(rotation=0)

plt.show()

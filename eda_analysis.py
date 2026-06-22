import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("===== EXPLORATORY DATA ANALYSIS PROJECT =====")

# Load Dataset
df = pd.read_csv("student_dataset.csv")

# Display Dataset
print("\n===== DATASET =====")
print(df)

# Dataset Information
print("\n===== DATASET INFO =====")
print(df.info())

# Statistical Summary
print("\n===== STATISTICAL SUMMARY =====")
print(df.describe())

# Mean
print("\nAverage Marks:", df["Marks"].mean())

# Median
print("Median Marks:", df["Marks"].median())

# Missing Values
print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

# Correlation
print("\n===== CORRELATION =====")
print(df[["Age","Marks","Attendance"]].corr())

# Histogram
plt.figure(figsize=(6,4))
plt.hist(df["Marks"], bins=5)
plt.title("Marks Distribution")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()

# Boxplot
plt.figure(figsize=(6,4))
sns.boxplot(x=df["Marks"])
plt.title("Marks Boxplot")
plt.show()

# Scatter Plot
plt.figure(figsize=(6,4))
plt.scatter(df["Attendance"], df["Marks"])
plt.title("Attendance vs Marks")
plt.xlabel("Attendance")
plt.ylabel("Marks")
plt.show()

# Heatmap
plt.figure(figsize=(6,4))
sns.heatmap(df[["Age","Marks","Attendance"]].corr(),
            annot=True)
plt.title("Correlation Heatmap")
plt.show()

print("\n===== PROJECT COMPLETED SUCCESSFULLY =====")
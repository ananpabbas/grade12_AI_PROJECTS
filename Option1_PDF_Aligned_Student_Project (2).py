"""
CLASS XII AI (843)
PROJECT: STUDENT PERFORMANCE AND DROPOUT RISK PREDICTION SYSTEM

Based on the supplied 2026-27 project logbook.

Install:
pip install pandas matplotlib scikit-learn numpy

SOURCE-DOCUMENT LIMITATIONS:
- The logbook's 10-row sample contains only Student_ID, Attendance,
  Study_Hours and Previous_Marks.
- It does not supply historical assignment marks, class-test marks,
  participation, learning-difficulty labels or actual dropout status.
  These values are not invented in this program.
- The logbook describes Linear Regression but has no separate future
  marks column. This demonstration estimates Previous_Marks from
  Attendance and Study_Hours; it is not a validated future-marks forecast.
- Numerical risk thresholds are not specified in the logbook. The
  transparent rules below reproduce its four example risk outcomes.
- A genuine dropout classifier and classification metrics require
  actual labelled Continued/Discontinued records.
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    mean_absolute_error, mean_squared_error,
    accuracy_score, precision_score, recall_score,
    f1_score, confusion_matrix
)


# 1. DATA ACQUISITION - EXACT 10-RECORD DATASET FROM THE LOGBOOK

data = {
    "Student_ID": ["S01", "S02", "S03", "S04", "S05",
                   "S06", "S07", "S08", "S09", "S10"],
    "Attendance": [95, 65, 88, 72, 98, 60, 82, 90, 68, 94],
    "Study_Hours": [3, 1, 2, 2, 4, 1, 3, 2, 1, 3],
    "Previous_Marks": [85, 45, 76, 55, 92, 40, 70, 80, 48, 88]
}

df = pd.DataFrame(data)

print("=" * 65)
print("STUDENT PERFORMANCE AND DROPOUT RISK PREDICTION SYSTEM")
print("=" * 65)
print("\\n1. STUDENT DATASET")
print(df.to_string(index=False))


# 2. DATA PREPROCESSING AND DATA QUALITY CHECK

print("\\n2. DATA PREPROCESSING")
print("\\nMissing values:")
print(df.isnull().sum())
print("\\nDuplicate records:", df.duplicated().sum())

df = df.drop_duplicates()

numeric_columns = ["Attendance", "Study_Hours", "Previous_Marks"]
for column in numeric_columns:
    if df[column].isnull().any():
        df[column] = df[column].fillna(df[column].mean())

print("\\nDataset after preprocessing:")
print(df.to_string(index=False))


# 3. DATA EXPLORATION

print("\\n3. DATA EXPLORATION")
print("\\nStatistical summary:")
print(df.describe())
print("\\nAverage attendance:", round(df["Attendance"].mean(), 2), "%")
print("Average study hours:", round(df["Study_Hours"].mean(), 2))
print("Average previous marks:", round(df["Previous_Marks"].mean(), 2), "%")


# 4. DATA VISUALIZATION

print("\\n4. DATA VISUALIZATION")

plt.figure(figsize=(9, 5))
plt.bar(df["Student_ID"], df["Attendance"])
plt.xlabel("Student ID")
plt.ylabel("Attendance (%)")
plt.title("Student Attendance Analysis")
plt.ylim(0, 100)
plt.tight_layout()
plt.show()

plt.figure(figsize=(9, 5))
plt.scatter(df["Study_Hours"], df["Previous_Marks"])
plt.xlabel("Study Hours Per Day")
plt.ylabel("Previous Marks (%)")
plt.title("Study Hours vs Academic Performance")
plt.tight_layout()
plt.show()

plt.figure(figsize=(9, 5))
plt.scatter(df["Attendance"], df["Previous_Marks"])
plt.xlabel("Attendance (%)")
plt.ylabel("Previous Marks (%)")
plt.title("Attendance vs Academic Performance")
plt.tight_layout()
plt.show()


# 5. MODELLING - LINEAR REGRESSION

print("\\n5. LINEAR REGRESSION MODEL")

# The sample table has no separate future/current examination marks
# column. Therefore, Previous_Marks is used as the target (y), and
# Attendance + Study_Hours are used as input features (X).
# If a separate examination-marks column is collected later, use it
# as y to predict that examination result.

X = df[["Attendance", "Study_Hours"]]
y = df["Previous_Marks"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LinearRegression()
model.fit(X_train, y_train)

print("Training records:", len(X_train))
print("Testing records:", len(X_test))
print("Linear Regression model trained successfully.")


# 6. PREDICTION AND REGRESSION EVALUATION

print("\\n6. MODEL PREDICTIONS")
predictions = model.predict(X_test)

for actual, predicted in zip(y_test, predictions):
    print("Actual Marks:", actual,
          "| Predicted Marks:", round(predicted, 2))

print("\\n7. MODEL EVALUATION")
mae = mean_absolute_error(y_test, predictions)
mse = mean_squared_error(y_test, predictions)
rmse = np.sqrt(mse)

print("Mean Absolute Error (MAE):", round(mae, 2))
print("Mean Squared Error (MSE):", round(mse, 2))
print("Root Mean Squared Error (RMSE):", round(rmse, 2))


# 7. RISK CLASSIFICATION - RULE-BASED PROTOTYPE

print("\\n8. STUDENT RISK ANALYSIS")

def risk_category(attendance, marks):
    """
    The logbook does not specify numerical thresholds.
    These demonstration rules reproduce its examples:
    95/88 = Low, 60/45 = Medium, 40/30 = High, 85/75 = Low.
    This is rule-based classification, not a trained dropout model.
    """
    if attendance < 50 or marks < 40:
        return "High Risk"
    elif attendance < 75 or marks < 50:
        return "Medium Risk"
    else:
        return "Low Risk"


for _, student in df.iterrows():
    risk = risk_category(student["Attendance"], student["Previous_Marks"])
    print(student["Student_ID"], ":", risk)


# 8. CLASSIFICATION EVALUATION - ONLY AFTER LABELLED DATA IS COLLECTED

print("\\n9. CLASSIFICATION EVALUATION")

def evaluate_classification(actual_status, predicted_status):
    """
    Use only with genuine actual and predicted labels:
    'Continued' and 'Discontinued'.
    Do not call this with invented labels.
    """
    print("Accuracy:", round(
        accuracy_score(actual_status, predicted_status), 2))
    print("Precision:", round(precision_score(
        actual_status, predicted_status,
        pos_label="Discontinued", zero_division=0), 2))
    print("Recall:", round(recall_score(
        actual_status, predicted_status,
        pos_label="Discontinued", zero_division=0), 2))
    print("F1-score:", round(f1_score(
        actual_status, predicted_status,
        pos_label="Discontinued", zero_division=0), 2))
    print("Confusion Matrix:")
    print(confusion_matrix(
        actual_status, predicted_status,
        labels=["Continued", "Discontinued"]))

print("Not calculated: the logbook sample has no actual dropout-status labels.")


# 9. PROTOTYPE - NEW STUDENT DATA ENTRY

print("\\n10. NEW STUDENT DETAILS")

try:
    student_id = input("Enter Student ID: ").strip()
    if not student_id:
        raise ValueError("Student ID cannot be empty.")

    attendance = float(input("Enter Attendance Percentage: "))
    study_hours = float(input("Enter Study Hours Per Day: "))

    # Additional fields listed in the logbook's Data section.
    # They are collected for the student record but cannot be used
    # for model training until historical training data is available.
    previous_marks = float(input("Enter Previous Examination Marks: "))
    assignment_marks = float(input("Enter Assignment Marks: "))
    class_test_marks = float(input("Enter Class Test Marks: "))
    participation = input(
        "Classroom Participation (Low/Medium/High): ").strip().capitalize()
    learning_difficulties = input(
        "Learning Difficulties? (Yes/No): ").strip().capitalize()

    if not 0 <= attendance <= 100:
        raise ValueError("Attendance must be between 0 and 100.")
    if study_hours < 0:
        raise ValueError("Study hours cannot be negative.")
    if not 0 <= previous_marks <= 100:
        raise ValueError("Previous marks must be between 0 and 100.")
    if not 0 <= assignment_marks <= 100:
        raise ValueError("Assignment marks must be between 0 and 100.")
    if not 0 <= class_test_marks <= 100:
        raise ValueError("Class test marks must be between 0 and 100.")
    if participation not in ["Low", "Medium", "High"]:
        raise ValueError("Participation must be Low, Medium or High.")
    if learning_difficulties not in ["Yes", "No"]:
        raise ValueError("Enter Yes or No for learning difficulties.")

    new_student = pd.DataFrame({
        "Attendance": [attendance],
        "Study_Hours": [study_hours]
    })

    predicted_marks = model.predict(new_student)[0]
    predicted_marks = max(0, min(100, predicted_marks))
    risk = risk_category(attendance, predicted_marks)

    print("\\n" + "=" * 50)
    print("STUDENT REPORT")
    print("=" * 50)
    print("Student ID:", student_id)
    print("Attendance:", attendance, "%")
    print("Study Hours Per Day:", study_hours)
    print("Previous Examination Marks:", previous_marks)
    print("Assignment Marks:", assignment_marks)
    print("Class Test Marks:", class_test_marks)
    print("Classroom Participation:", participation)
    print("Learning Difficulties:", learning_difficulties)
    print("\\nEstimated Marks:", round(predicted_marks, 2))
    print("Risk Category:", risk)

    print("\\nACADEMIC SUPPORT SUGGESTION")
    if risk == "High Risk":
        print("Provide individual academic support and regular monitoring.")
    elif risk == "Medium Risk":
        print("Provide additional guidance and monitor progress.")
    else:
        print("Continue regular monitoring and encourage the student.")

    if learning_difficulties == "Yes":
        print("Provide suitable learning support.")
    if participation == "Low":
        print("Encourage classroom participation.")

    print("\\nNote: Additional fields are recorded but not used by the trained")
    print("model because matching historical sample data is not provided.")

except ValueError as error:
    print("\\nInvalid Input:", error)


# 10. TESTING - FOUR EXAMPLES SHOWN IN THE LOGBOOK

print("\\n11. SYSTEM TESTING")

test_cases = [
    ("S101", 95, 88, "Low Risk"),
    ("S102", 60, 45, "Medium Risk"),
    ("S103", 40, 30, "High Risk"),
    ("S104", 85, 75, "Low Risk")
]

for student_id, attendance, marks, expected in test_cases:
    actual = risk_category(attendance, marks)
    result = "PASS" if actual == expected else "FAIL"
    print(student_id, "| Attendance:", attendance,
          "| Marks:", marks, "| Expected:", expected,
          "| Actual:", actual, "| Test:", result)


# 11. PROJECT CONCLUSION

print("\\n" + "=" * 65)
print("PROJECT COMPLETED")
print("=" * 65)
print("The system analyses the available student dataset.")
print("It displays data summaries and visualisations.")
print("It demonstrates Linear Regression and regression evaluation.")
print("It assigns risk categories using the prototype rules.")
print("It accepts new student details and provides support suggestions.")
print("\\nThis system assists teachers and does not replace their judgement.")
print("Student data must be collected with permission and kept confidential.")
print("A genuine dropout prediction model requires labelled dropout data.")

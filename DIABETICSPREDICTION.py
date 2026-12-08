# DIABETES RISK PREDICTION
# Machine Learning with Tkinter GUI
# Class 12 Artificial Intelligence Project

import tkinter as tk
from tkinter import messagebox
import numpy as np
from sklearn.ensemble import RandomForestClassifier

# STEP 1: Create sample training dataset
# These are artificial classroom demonstration records.
# They are NOT real clinical data.

X = np.array([
    [22, 90, 21, 70, 0],
    [25, 95, 22, 72, 0],
    [28, 100, 23, 75, 0],
    [30, 105, 24, 76, 0],
    [32, 110, 25, 78, 0],
    [35, 115, 26, 80, 0],
    [40, 125, 28, 82, 1],
    [45, 140, 30, 85, 1],
    [50, 150, 32, 90, 1],
    [55, 160, 34, 92, 1],
    [60, 170, 35, 95, 1],
    [65, 180, 36, 98, 1],
    [24, 100, 22, 75, 0],
    [29, 108, 24, 78, 0],
    [38, 130, 29, 84, 1],
    [42, 145, 31, 88, 1],
    [48, 155, 33, 90, 1],
    [52, 165, 35, 94, 1],
    [27, 92, 21, 72, 0],
    [33, 118, 26, 80, 0]
])

# Demo labels: 0 = Lower pattern, 1 = Higher pattern
y = np.array([
    0, 0, 0, 0, 0,
    0, 1, 1, 1, 1,
    1, 1, 0, 0, 1,
    1, 1, 1, 0, 0
])

# STEP 2: Train the Machine Learning model

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)

# STEP 3: Create GUI window

root = tk.Tk()

root.title("Diabetes Prediction System")
root.geometry("550x600")
root.configure(bg="#EAF4FC")

# STEP 4: Heading

title = tk.Label(
    root,
    text="DIABETES RISK PREDICTION",
    font=("Arial", 19, "bold"),
    bg="#EAF4FC",
    fg="#123B65"
)

title.pack(pady=20)

subtitle = tk.Label(
    root,
    text="Machine Learning Based Demonstration",
    font=("Arial", 11),
    bg="#EAF4FC"
)

subtitle.pack()

# STEP 5: Create input form

form = tk.Frame(root, bg="#EAF4FC")
form.pack(pady=25)

def create_input(label_text, row):

    label = tk.Label(
        form,
        text=label_text,
        font=("Arial", 12),
        bg="#EAF4FC",
        width=20,
        anchor="w"
    )

    label.grid(row=row, column=0, padx=10, pady=10)

    entry = tk.Entry(
        form,
        font=("Arial", 12),
        width=20
    )

    entry.grid(row=row, column=1, padx=10)

    return entry

age_entry = create_input("Age (years):", 0)

glucose_entry = create_input(
    "Glucose level:", 1
)

bmi_entry = create_input("BMI:", 2)

bp_entry = create_input(
    "Blood Pressure:", 3
)

# STEP 6: Family history selection

family_label = tk.Label(
    form,
    text="Family History:",
    font=("Arial", 12),
    bg="#EAF4FC",
    width=20,
    anchor="w"
)

family_label.grid(row=4, column=0, padx=10, pady=10)

family_var = tk.StringVar(value="No")

family_menu = tk.OptionMenu(
    form,
    family_var,
    "Yes",
    "No"
)

family_menu.config(font=("Arial", 11))

family_menu.grid(row=4, column=1)

# STEP 7: Prediction function

def predict():

    try:

        age = float(age_entry.get())

        glucose = float(glucose_entry.get())

        bmi = float(bmi_entry.get())

        bp = float(bp_entry.get())

        family = 1 if family_var.get() == "Yes" else 0

        # Validate input

        if not (1 <= age <= 120):
            raise ValueError("Enter a valid age.")

        if not (1 <= glucose <= 1000):
            raise ValueError("Enter a valid glucose value.")

        if not (1 <= bmi <= 100):
            raise ValueError("Enter a valid BMI.")

        if not (1 <= bp <= 300):
            raise ValueError("Enter a valid blood pressure value.")

        # Prepare input for prediction

        new_data = np.array([[
            age,
            glucose,
            bmi,
            bp,
            family
        ]])

        # Predict using trained model

        result = model.predict(new_data)

        # Display result

        if result[0] == 1:

            output_label.config(
                text="Higher-pattern demo result",
                fg="#C0392B"
            )

        else:

            output_label.config(
                text="Lower-pattern demo result",
                fg="#228B22"
            )

        note_label.config(
            text="Educational demonstration only.\n"
                 "This is NOT a medical risk assessment or diagnosis."
        )

    except ValueError as e:

        messagebox.showerror(
            "Invalid Input",
            str(e) if str(e) else "Please enter valid numbers."
        )

# STEP 8: Predict button

predict_button = tk.Button(
    root,
    text="PREDICT",
    font=("Arial", 14, "bold"),
    bg="#1769AA",
    fg="white",
    width=18,
    command=predict
)

predict_button.pack(pady=15)

# STEP 9: Display result

output_label = tk.Label(
    root,
    text="Prediction will appear here",
    font=("Arial", 14, "bold"),
    bg="#EAF4FC"
)

output_label.pack(pady=15)

note_label = tk.Label(
    root,
    text="",
    font=("Arial", 10),
    bg="#EAF4FC",
    fg="#555555",
    justify="center"
)

note_label.pack(pady=5)

# STEP 10: Run application

root.mainloop()

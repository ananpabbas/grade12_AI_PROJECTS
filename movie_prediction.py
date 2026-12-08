import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# Generate Sample Movie Dataset
genres = {
    "Action": 3,
    "Comedy": 2,
    "Drama": 1,
    "Thriller": 2
}

records = []

for genre, bonus in genres.items():
    for budget in [10, 20, 40, 60]:
        for marketing in [2, 5, 10]:
            for runtime in [100, 130, 160]:
                for star in [3, 6, 9]:

                    score = (
                        budget * 0.10
                        + marketing * 1.3
                        + star * 2.5
                        + bonus
                        - abs(runtime - 130) * 0.05
                    )

                    result = "Hit" if score >= 24 else "Flop"

                    records.append([
                        genre, budget, marketing,
                        runtime, star, result
                    ])

df = pd.DataFrame(records, columns=[
    "Genre", "Budget", "Marketing",
    "Runtime", "Star_Power", "Success"
])

# Save Dataset
df.to_csv("movie_dataset.csv", index=False)

# Input and Target
X = df[[
    "Genre", "Budget", "Marketing",
    "Runtime", "Star_Power"
]]
y = df["Success"]

# Split Dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Preprocessing and ML Model
preprocessor = ColumnTransformer([
    ("genre", OneHotEncoder(handle_unknown="ignore"), ["Genre"])
], remainder="passthrough")

model = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", RandomForestClassifier(
        n_estimators=100, random_state=42
    ))
])

# Train Model
model.fit(X_train, y_train)

# Test Model
predictions = model.predict(X_test)
accuracy = accuracy_score(y_test, predictions)

# GUI Window
root = tk.Tk()
root.title("Movie Success Prediction System")
root.geometry("650x700")
root.configure(bg="#e8edf5")
root.resizable(False, False)

tk.Label(
    root,
    text="MOVIE SUCCESS PREDICTION",
    font=("Arial", 20, "bold"),
    bg="#172554", fg="white", pady=22
).pack(fill="x")

tk.Label(
    root,
    text="AI Based Movie Classification System",
    font=("Arial", 12),
    bg="#e8edf5", fg="#172554"
).pack(pady=12)

frame = tk.Frame(root, bg="white", padx=35, pady=20)
frame.pack(padx=35, pady=10, fill="both")

def add_label(row, text):
    tk.Label(
        frame, text=text,
        font=("Arial", 11, "bold"),
        bg="white"
    ).grid(row=row, column=0, sticky="w", pady=13)

add_label(0, "Movie Name")
name_entry = ttk.Entry(frame, width=25)
name_entry.grid(row=0, column=1, pady=13)

add_label(1, "Movie Genre")
genre_box = ttk.Combobox(
    frame, values=list(genres.keys()),
    state="readonly", width=22
)
genre_box.grid(row=1, column=1, pady=13)
genre_box.set("Action")

fields = [
    ("Movie Budget (Crores)", 2),
    ("Marketing Cost (Crores)", 3),
    ("Movie Runtime (Minutes)", 4),
    ("Star Power (1-10)", 5)
]

entries = {}

for label, row in fields:
    add_label(row, label)
    entry = ttk.Entry(frame, width=25)
    entry.grid(row=row, column=1, pady=13)
    entries[label] = entry

# Prediction Function
def predict():

    name = name_entry.get().strip()

    if not name:
        messagebox.showerror("Error", "Enter movie name")
        return

    try:
        budget = float(entries["Movie Budget (Crores)"].get())
        marketing = float(entries["Marketing Cost (Crores)"].get())
        runtime = float(entries["Movie Runtime (Minutes)"].get())
        star = float(entries["Star Power (1-10)"].get())

        if budget <= 0 or marketing < 0:
            raise ValueError("Enter valid budget and marketing cost")

        if not 30 <= runtime <= 300:
            raise ValueError("Runtime must be between 30 and 300")

        if not 1 <= star <= 10:
            raise ValueError("Star power must be between 1 and 10")

        if budget > 5000 or marketing > 5000:
            raise ValueError("Enter realistic cost values")

        sample = pd.DataFrame([{
            "Genre": genre_box.get(),
            "Budget": budget,
            "Marketing": marketing,
            "Runtime": runtime,
            "Star_Power": star
        }])

        result = model.predict(sample)[0]
        probabilities = model.predict_proba(sample)[0]
        confidence = max(probabilities) * 100

        output.config(
            text=(
                f"Movie: {name}\n"
                f"Prediction: {result}\n"
                f"Model Confidence: {confidence:.1f}%"
            ),
            fg="#166534" if result == "Hit" else "#b91c1c"
        )

    except ValueError as e:
        messagebox.showerror("Invalid Input", str(e))

# Clear Function
def clear():
    name_entry.delete(0, tk.END)
    genre_box.set("Action")

    for entry in entries.values():
        entry.delete(0, tk.END)

    output.config(text="Enter movie details to predict success", fg="#172554")

# Buttons
buttons = tk.Frame(root, bg="#e8edf5")
buttons.pack(pady=15)

tk.Button(
    buttons, text="PREDICT MOVIE SUCCESS",
    command=predict, bg="#166534", fg="white",
    font=("Arial", 11, "bold"), padx=15, pady=12
).grid(row=0, column=0, padx=8)

tk.Button(
    buttons, text="CLEAR",
    command=clear, bg="#b91c1c", fg="white",
    font=("Arial", 11, "bold"), padx=25, pady=12
).grid(row=0, column=1, padx=8)

# Result Display
output = tk.Label(
    root,
    text="Enter movie details to predict success",
    font=("Arial", 13, "bold"),
    bg="white", fg="#172554",
    width=55, height=5, relief="groove"
)
output.pack(pady=12)

# Accuracy Display
tk.Label(
    root,
    text=f"Model Test Accuracy: {accuracy * 100:.2f}%",
    font=("Arial", 11, "bold"),
    bg="#e8edf5", fg="#172554"
).pack(pady=5)

tk.Label(
    root,
    text="CBSE Class 12 | Artificial Intelligence (843)",
    font=("Arial", 10),
    bg="#e8edf5"
).pack(pady=8)

root.mainloop()

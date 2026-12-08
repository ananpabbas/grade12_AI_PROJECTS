"""
SMARTVALUE AI - INDIAN RESIDENTIAL PROPERTY VALUATION
Class XII AI Project | Tkinter GUI

Logbook prototype fields (pages 13-15):
Location, Area (sq. ft.), Bedrooms, Bathrooms, Building Age.

DATA LIMITATION:
The logbook contains only five sample property rows. Five records are
not enough for reliable machine-learning training/testing. To make this
educational prototype runnable, this program creates a SIMULATED dataset
around those five examples. Simulated records are not real property sales
or verified market prices. Replace create_demo_dataset() with a large,
verified Indian property dataset before claiming real-world accuracy.

Install:
    pip install pandas numpy scikit-learn matplotlib
Run:
    python smartvalue_india.py
"""

import tkinter as tk
from tkinter import ttk, messagebox
import threading
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Five sample records from the Indian sample table in the logbook (page 13).
SAMPLES = [
    ("Kochi", 1200, 2, 2, 5, 4500000),
    ("Thrissur", 1500, 3, 2, 4, 5500000),
    ("Ernakulam", 1800, 3, 3, 2, 7500000),
    ("Kottayam", 1100, 2, 1, 8, 3500000),
    ("Kozhikode", 1600, 3, 2, 7, 5500000),
]
CITIES = [r[0] for r in SAMPLES]
FEATURES = ["Location", "Area", "Bedrooms", "Bathrooms", "Age"]
NUMERIC = ["Area", "Bedrooms", "Bathrooms", "Age"]


def create_demo_dataset(rows_per_city=120, seed=42):
    """Generate simulated examples around the five logbook sample rows."""
    rng = np.random.default_rng(seed)
    records = []
    for city, base_area, base_bed, base_bath, base_age, base_price in SAMPLES:
        for _ in range(rows_per_city):
            area = max(450, rng.normal(base_area, 180))
            bedrooms = int(np.clip(round(rng.normal(base_bed, .7)), 1, 6))
            bathrooms = int(np.clip(round(rng.normal(base_bath, .6)), 1, 5))
            age = int(np.clip(round(rng.normal(base_age, 5)), 0, 40))
            # Illustrative simulated variation; not a real market-price formula.
            price = (base_price + (area-base_area)*3200
                     + (bedrooms-base_bed)*350000
                     + (bathrooms-base_bath)*250000
                     - (age-base_age)*45000
                     + rng.normal(0, 450000))
            records.append({
                "Location": city, "Area": round(area, 1),
                "Bedrooms": bedrooms, "Bathrooms": bathrooms,
                "Age": age, "Price": max(1200000, round(price))
            })
    return pd.DataFrame(records)


def train_model():
    data = create_demo_dataset()
    X, y = data[FEATURES], data["Price"]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=.20, random_state=42
    )
    prep = ColumnTransformer([
        ("city", OneHotEncoder(handle_unknown="ignore"), ["Location"]),
        ("numbers", "passthrough", NUMERIC)
    ])
    model = Pipeline([
        ("preprocessing", prep),
        ("regression", LinearRegression())
    ])
    model.fit(X_train, y_train)
    predicted = model.predict(X_test)
    scores = {
        "MAE": mean_absolute_error(y_test, predicted),
        "MSE": mean_squared_error(y_test, predicted),
        "R2": r2_score(y_test, predicted),
        "total": len(data), "train": len(X_train), "test": len(X_test)
    }
    return model, scores, y_test, predicted


class SmartValueIndia:
    def __init__(self, root):
        self.root = root
        root.title("SmartValue AI | Indian Property Valuation")
        root.geometry("1080x760")
        root.minsize(900, 650)
        root.configure(bg="#f1f5f9")
        self.model = None
        self.build_gui()
        threading.Thread(target=self.train_worker, daemon=True).start()

    def build_gui(self):
        header = tk.Frame(self.root, bg="#17365d", padx=22, pady=17)
        header.pack(fill="x")
        tk.Label(header, text="SMARTVALUE AI", font=("Arial", 23, "bold"),
                 fg="white", bg="#17365d").pack(anchor="w")
        tk.Label(header, text="Indian Residential Property Valuation Using Machine Learning",
                 font=("Arial", 11), fg="#dbeafe", bg="#17365d").pack(anchor="w")

        body = tk.Frame(self.root, bg="#f1f5f9", padx=18, pady=15)
        body.pack(fill="both", expand=True)
        left = tk.Frame(body, bg="white", padx=18, pady=16,
                        highlightbackground="#d8e1ec", highlightthickness=1)
        left.pack(side="left", fill="y", padx=(0, 12))
        tk.Label(left, text="Enter Property Details", font=("Arial", 15, "bold"),
                 fg="#17365d", bg="white").pack(anchor="w", pady=(0, 12))

        tk.Label(left, text="Location", font=("Arial", 9, "bold"),
                 fg="#334155", bg="white").pack(anchor="w")
        self.city = tk.StringVar(value="Kochi")
        ttk.Combobox(left, textvariable=self.city, values=CITIES,
                     state="readonly", width=27).pack(anchor="w", pady=(3, 9))

        self.inputs = {}
        for label, key, default in [
            ("Area (square feet)", "Area", "1200"),
            ("Number of bedrooms", "Bedrooms", "2"),
            ("Number of bathrooms", "Bathrooms", "2"),
            ("Building age (years)", "Age", "5")
        ]:
            tk.Label(left, text=label, font=("Arial", 9, "bold"),
                     fg="#334155", bg="white").pack(anchor="w")
            entry = ttk.Entry(left, width=30)
            entry.insert(0, default)
            entry.pack(anchor="w", pady=(3, 9))
            self.inputs[key] = entry

        self.predict_btn = tk.Button(
            left, text="PREDICT PROPERTY PRICE", command=self.predict,
            state="disabled", bg="#2563eb", fg="white",
            activebackground="#1d4ed8", activeforeground="white",
            font=("Arial", 10, "bold"), relief="flat", pady=11, cursor="hand2"
        )
        self.predict_btn.pack(fill="x", pady=(12, 7))
        tk.Button(left, text="Clear Inputs", command=self.clear,
                  bg="#e2e8f0", fg="#17365d", relief="flat",
                  font=("Arial", 9, "bold"), pady=8).pack(fill="x")
        tk.Label(left, text="Input fields follow the Indian property prototype in the logbook.",
                 wraplength=235, justify="left", font=("Arial", 8),
                 fg="#64748b", bg="white").pack(anchor="w", pady=(13, 0))

        right = tk.Frame(body, bg="#f1f5f9")
        right.pack(side="left", fill="both", expand=True)
        result = tk.Frame(right, bg="white", padx=18, pady=16,
                          highlightbackground="#d8e1ec", highlightthickness=1)
        result.pack(fill="x")
        tk.Label(result, text="ESTIMATED PROPERTY PRICE", font=("Arial", 11, "bold"),
                 fg="#64748b", bg="white").pack(anchor="w")
        self.result = tk.Label(result, text="Training the model...",
                               font=("Arial", 23, "bold"), fg="#1d4ed8",
                               bg="white", wraplength=600, justify="left")
        self.result.pack(anchor="w", pady=(8, 3))
        self.status = tk.Label(result, text="Preparing the demonstration dataset...",
                               font=("Arial", 9), fg="#64748b", bg="white")
        self.status.pack(anchor="w")

        metrics = tk.Frame(right, bg="white", padx=16, pady=13,
                           highlightbackground="#d8e1ec", highlightthickness=1)
        metrics.pack(fill="x", pady=11)
        tk.Label(metrics, text="MODEL EVALUATION", font=("Arial", 13, "bold"),
                 fg="#17365d", bg="white").pack(anchor="w", pady=(0, 7))
        self.report = tk.Text(metrics, height=6, font=("Consolas", 10),
                              bg="#f8fafc", fg="#334155", relief="flat",
                              padx=9, pady=7, wrap="word")
        self.report.pack(fill="x")
        self.report.insert("1.0", "Evaluation results will appear after training.")
        self.report.configure(state="disabled")

        graph = tk.Frame(right, bg="white", padx=12, pady=10,
                         highlightbackground="#d8e1ec", highlightthickness=1)
        graph.pack(fill="both", expand=True)
        tk.Label(graph, text="ACTUAL vs PREDICTED PROPERTY PRICES",
                 font=("Arial", 11, "bold"), fg="#17365d",
                 bg="white").pack(anchor="w")
        self.graph_frame = tk.Frame(graph, bg="white")
        self.graph_frame.pack(fill="both", expand=True)
        tk.Label(self.root,
                 text="Educational demonstration using simulated data — not a verified market valuation.",
                 font=("Arial", 8), fg="#475569", bg="#e2e8f0", pady=7).pack(side="bottom", fill="x")

    def train_worker(self):
        try:
            result = train_model()
            self.root.after(0, lambda: self.training_done(result))
        except Exception as exc:
            self.root.after(0, lambda: messagebox.showerror("Training Error", str(exc)))

    def training_done(self, result):
        self.model, m, self.actual, self.predicted = result
        self.predict_btn.configure(state="normal")
        self.status.configure(text="Model ready | Linear Regression | Five sample cities")
        self.result.configure(text="Enter property details and click Predict.")
        report = (
            "Algorithm: Linear Regression\n"
            f"Demonstration records: {m['total']}\n"
            f"Training (80%): {m['train']}   Testing (20%): {m['test']}\n\n"
            f"MAE: ₹{m['MAE']:,.0f}\nMSE: {m['MSE']:,.0f}\nR²: {m['R2']:.4f}\n\n"
            "Scores are calculated on simulated test data."
        )
        self.report.configure(state="normal")
        self.report.delete("1.0", "end")
        self.report.insert("1.0", report)
        self.report.configure(state="disabled")
        self.draw_graph()

    def predict(self):
        if self.model is None:
            return
        try:
            area = float(self.inputs["Area"].get())
            beds = int(self.inputs["Bedrooms"].get())
            baths = int(self.inputs["Bathrooms"].get())
            age = int(self.inputs["Age"].get())
            if area <= 0:
                raise ValueError("Area must be greater than zero.")
            if not 1 <= beds <= 10:
                raise ValueError("Bedrooms must be between 1 and 10.")
            if not 1 <= baths <= 10:
                raise ValueError("Bathrooms must be between 1 and 10.")
            if not 0 <= age <= 100:
                raise ValueError("Building age must be between 0 and 100.")
            row = pd.DataFrame([{
                "Location": self.city.get(), "Area": area,
                "Bedrooms": beds, "Bathrooms": baths, "Age": age
            }], columns=FEATURES)
            price = max(0, float(self.model.predict(row)[0]))
            self.result.configure(text=f"₹ {price:,.0f}")
            self.status.configure(
                text=f"{self.city.get()} | {area:,.0f} sq. ft. | Demonstration estimate only"
            )
        except ValueError as exc:
            messagebox.showerror("Check Input", str(exc))

    def clear(self):
        self.city.set("Kochi")
        for key, value in {"Area": "1200", "Bedrooms": "2",
                           "Bathrooms": "2", "Age": "5"}.items():
            self.inputs[key].delete(0, "end")
            self.inputs[key].insert(0, value)
        self.result.configure(text="Enter property details and click Predict.")

    def draw_graph(self):
        fig, ax = plt.subplots(figsize=(6.1, 2.7), dpi=90)
        ax.scatter(self.actual, self.predicted, alpha=.45, s=13)
        lo = min(float(self.actual.min()), float(self.predicted.min()))
        hi = max(float(self.actual.max()), float(self.predicted.max()))
        ax.plot([lo, hi], [lo, hi], linestyle="--")
        ax.set_xlabel("Actual price (₹)")
        ax.set_ylabel("Predicted price (₹)")
        ax.ticklabel_format(style="plain", axis="both")
        ax.grid(True, alpha=.25)
        fig.tight_layout()
        canvas = FigureCanvasTkAgg(fig, master=self.graph_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)
        plt.close(fig)


if __name__ == "__main__":
    window = tk.Tk()
    app = SmartValueIndia(window)
    window.mainloop()

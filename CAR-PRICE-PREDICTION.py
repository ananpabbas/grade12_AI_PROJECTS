import tkinter as tk
from tkinter import messagebox
import pandas as pd
from sklearn.ensemble import RandomForestRegressor

# ---------------------------------
# 1. Create Sample Dataset
# ---------------------------------

data = {
    "Year": [
        2015, 2016, 2017, 2018, 2019,
        2015, 2017, 2018, 2020, 2021,
        2016, 2017, 2019, 2020, 2022,
        2014, 2016, 2018, 2021, 2022
    ],

    "Present_Price": [
        5.5, 6.0, 7.0, 8.0, 9.0,
        4.5, 6.5, 7.5, 10.0, 12.0,
        5.0, 8.0, 9.5, 11.0, 14.0,
        4.0, 5.5, 8.5, 13.0, 15.0
    ],

    "Kms_Driven": [
        40000, 35000, 30000, 25000, 20000,
        60000, 45000, 40000, 18000, 15000,
        50000, 30000, 22000, 18000, 10000,
        80000, 55000, 35000, 12000, 8000
    ],

    "Owner": [
        1, 1, 1, 1, 1,
        2, 1, 1, 1, 1,
        2, 1, 1, 1, 1,
        3, 2, 1, 1, 1
    ],

    "Fuel": [
        0, 0, 1, 0, 1,
        0, 1, 0, 1, 0,
        0, 1, 0, 1, 0,
        0, 0, 1, 0, 1
    ],

    "Seller": [
        0, 0, 0, 1, 0,
        0, 1, 0, 0, 1,
        0, 0, 1, 0, 0,
        0, 1, 0, 0, 1
    ],

    "Transmission": [
        0, 0, 1, 0, 1,
        0, 1, 0, 1, 0,
        0, 1, 0, 1, 0,
        0, 0, 1, 0, 1
    ],

    "Selling_Price": [
        3.5, 4.0, 5.0, 6.0, 7.5,
        2.5, 4.5, 5.5, 8.0, 10.0,
        3.0, 5.5, 7.0, 9.0, 12.0,
        1.5, 3.0, 6.0, 10.0, 13.0
    ]
}

df = pd.DataFrame(data)

# ---------------------------------
# 2. Prepare Training Data
# ---------------------------------

X = df.drop("Selling_Price", axis=1)
y = df["Selling_Price"]

# ---------------------------------
# 3. Train Machine Learning Model
# ---------------------------------

model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)

# ---------------------------------
# 4. Prediction Function
# ---------------------------------

def predict_price():

    try:
        year = int(year_entry.get())
        price = float(price_entry.get())
        kms = float(kms_entry.get())
        owner = int(owner_entry.get())

        fuel = fuel_var.get()
        seller = seller_var.get()
        transmission = transmission_var.get()

        if year < 1990 or year > 2026:
            messagebox.showerror(
                "Invalid Input",
                "Enter a valid manufacturing year."
            )
            return

        if price <= 0 or kms < 0:
            messagebox.showerror(
                "Invalid Input",
                "Price must be positive and kilometres cannot be negative."
            )
            return

        if owner not in [0, 1, 2, 3]:
            messagebox.showerror(
                "Invalid Input",
                "Owner must be between 0 and 3."
            )
            return

        # Convert categories into numbers

        fuel_value = 0 if fuel == "Petrol" else 1

        seller_value = (
            0 if seller == "Individual" else 1
        )

        transmission_value = (
            0 if transmission == "Manual" else 1
        )

        # Create input for prediction

        new_car = pd.DataFrame([{
            "Year": year,
            "Present_Price": price,
            "Kms_Driven": kms,
            "Owner": owner,
            "Fuel": fuel_value,
            "Seller": seller_value,
            "Transmission": transmission_value
        }])

        # Predict selling price

        prediction = model.predict(new_car)[0]

        result_label.config(
            text="Estimated Selling Price: ₹"
                 + str(round(prediction, 2))
                 + " Lakhs",
            fg="green"
        )

    except ValueError:
        messagebox.showerror(
            "Input Error",
            "Please enter valid numerical values."
        )


# ---------------------------------
# 5. Clear Function
# ---------------------------------

def clear_fields():

    year_entry.delete(0, tk.END)
    price_entry.delete(0, tk.END)
    kms_entry.delete(0, tk.END)
    owner_entry.delete(0, tk.END)

    fuel_var.set("Petrol")
    seller_var.set("Individual")
    transmission_var.set("Manual")

    result_label.config(
        text="Estimated Selling Price will appear here",
        fg="black"
    )


# ---------------------------------
# 6. Create GUI Window
# ---------------------------------

root = tk.Tk()

root.title("Car Price Prediction System")
root.geometry("500x650")
root.configure(bg="#EAF2F8")

title = tk.Label(
    root,
    text="CAR PRICE PREDICTION",
    font=("Arial", 20, "bold"),
    bg="#EAF2F8",
    fg="#154360"
)

title.pack(pady=15)


# ---------------------------------
# 7. Input Fields
# ---------------------------------

def create_label(text):
    label = tk.Label(
        root,
        text=text,
        font=("Arial", 11),
        bg="#EAF2F8"
    )
    label.pack()

def create_entry():
    entry = tk.Entry(
        root,
        font=("Arial", 11),
        width=30
    )
    entry.pack(pady=5)
    return entry


create_label("Manufacturing Year")
year_entry = create_entry()

create_label("Present Price (in Lakhs)")
price_entry = create_entry()

create_label("Kilometres Driven")
kms_entry = create_entry()

create_label("Number of Previous Owners (0 to 3)")
owner_entry = create_entry()


# Fuel Type

create_label("Fuel Type")

fuel_var = tk.StringVar(value="Petrol")

fuel_menu = tk.OptionMenu(
    root, fuel_var, "Petrol", "Diesel"
)
fuel_menu.pack(pady=5)


# Seller Type

create_label("Seller Type")

seller_var = tk.StringVar(value="Individual")

seller_menu = tk.OptionMenu(
    root, seller_var, "Individual", "Dealer"
)
seller_menu.pack(pady=5)


# Transmission Type

create_label("Transmission Type")

transmission_var = tk.StringVar(value="Manual")

transmission_menu = tk.OptionMenu(
    root,
    transmission_var,
    "Manual",
    "Automatic"
)
transmission_menu.pack(pady=5)


# ---------------------------------
# 8. Buttons
# ---------------------------------

predict_button = tk.Button(
    root,
    text="PREDICT CAR PRICE",
    command=predict_price,
    font=("Arial", 12, "bold"),
    bg="#2874A6",
    fg="white",
    width=22
)

predict_button.pack(pady=15)


clear_button = tk.Button(
    root,
    text="CLEAR",
    command=clear_fields,
    font=("Arial", 11),
    bg="#D5D8DC",
    width=15
)

clear_button.pack()


# ---------------------------------
# 9. Display Prediction
# ---------------------------------

result_label = tk.Label(
    root,
    text="Estimated Selling Price will appear here",
    font=("Arial", 12, "bold"),
    bg="#EAF2F8",
    fg="black",
    wraplength=450
)

result_label.pack(pady=20)


# ---------------------------------
# 10. Run Application
# ---------------------------------

root.mainloop()

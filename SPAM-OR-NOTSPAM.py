import tkinter as tk
from tkinter import messagebox
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline

# STEP 1: Create sample training dataset

messages = [
    "Congratulations you won a free prize",
    "Claim your free gift now",
    "You have won a lottery",
    "Click here to claim your reward",
    "Win cash prizes now",
    "Get free recharge today",
    "You are selected for a lucky draw",
    "Urgent claim your free voucher",
    "Earn money from home",
    "Limited offer buy now",
    "You won a free mobile phone",
    "Send your bank details to receive prize",
    "Congratulations you are a winner",
    "Get a free shopping coupon",
    "Exclusive offer available now",
    "Claim your bonus immediately",
    "Free entry in lucky contest",
    "You have received a cash reward",
    "Click this link to win money",
    "Get special discount today",

    "Hello how are you",
    "Please call me tomorrow",
    "I will meet you at school",
    "Please bring your notebook",
    "Your class starts at nine",
    "Thank you for your help",
    "Where are you going",
    "I am coming home",
    "Please send me the notes",
    "The meeting is scheduled for Monday",
    "Have a nice day",
    "Can you help me with homework",
    "I will call you later",
    "Your assignment is ready",
    "Let us meet after class",
    "Please attend the meeting",
    "Good morning everyone",
    "I have completed my homework",
    "See you tomorrow",
    "Please share the timetable"
]

# STEP 2: Create labels
# 1 = Spam
# 0 = Not Spam

labels = [
    1, 1, 1, 1, 1,
    1, 1, 1, 1, 1,
    1, 1, 1, 1, 1,
    1, 1, 1, 1, 1,

    0, 0, 0, 0, 0,
    0, 0, 0, 0, 0,
    0, 0, 0, 0, 0,
    0, 0, 0, 0, 0
]

# STEP 3: Create Machine Learning model

model = Pipeline([
    ("vectorizer", TfidfVectorizer()),
    ("classifier", MultinomialNB())
])

# STEP 4: Train the model

model.fit(messages, labels)

print("Spam Detection Model Trained Successfully!")

# STEP 5: Create GUI window

root = tk.Tk()

root.title("Spam Message Detection System")

root.geometry("600x520")

root.configure(bg="#EAF4FC")

# STEP 6: Create heading

title = tk.Label(
    root,
    text="SPAM MESSAGE DETECTOR",
    font=("Arial", 21, "bold"),
    bg="#EAF4FC",
    fg="#123B65"
)

title.pack(pady=20)

subtitle = tk.Label(
    root,
    text="Machine Learning Based Message Classification",
    font=("Arial", 11),
    bg="#EAF4FC"
)

subtitle.pack()

# STEP 7: Message input label

input_label = tk.Label(
    root,
    text="Enter Your Message:",
    font=("Arial", 13, "bold"),
    bg="#EAF4FC"
)

input_label.pack(pady=15)

# STEP 8: Create message input box

message_box = tk.Text(
    root,
    height=5,
    width=55,
    font=("Arial", 12),
    wrap=tk.WORD
)

message_box.pack(pady=5)

# STEP 9: Prediction function

def predict_message():

    user_message = message_box.get(
        "1.0", tk.END
    ).strip()

    if user_message == "":
        messagebox.showwarning(
            "Warning",
            "Please enter a message!"
        )
        return

    # Predict message category

    prediction = model.predict([user_message])

    # Display result

    if prediction[0] == 1:

        result_label.config(
            text="RESULT: SPAM MESSAGE",
            fg="#D62828"
        )

    else:

        result_label.config(
            text="RESULT: NOT SPAM",
            fg="#228B22"
        )

# STEP 10: Create Predict button

predict_button = tk.Button(
    root,
    text="CHECK MESSAGE",
    font=("Arial", 14, "bold"),
    bg="#1769AA",
    fg="white",
    width=20,
    command=predict_message
)
predict_button.pack(pady=20)

# STEP 11: Create result label

result_label = tk.Label(
    root,
    text="Prediction will appear here",
    font=("Arial", 16, "bold"),
    bg="#EAF4FC"
)

result_label.pack(pady=15)

# STEP 12: Clear function

def clear_message():

    message_box.delete("1.0", tk.END)

    result_label.config(
        text="Prediction will appear here",
        fg="#123B65"
    )

# STEP 13: Clear button

clear_button = tk.Button(
    root,
    text="CLEAR",
    font=("Arial", 11, "bold"),
    bg="#777777",
    fg="white",
    width=12,
    command=clear_message
)

clear_button.pack(pady=5)

# STEP 14: Footer

footer = tk.Label(
    root,
    text="AI Based Spam Detection Project",
    font=("Arial", 10),
    bg="#EAF4FC",
    fg="#555555"
)

footer.pack(pady=15)

# STEP 15: Run application
root.mainloop()

root.mainloop()

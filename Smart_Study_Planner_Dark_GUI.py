# AI-BASED SMART STUDY PLANNER
# Class 12 Artificial Intelligence (843)
# GUI version using Python Tkinter (standard library)

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime, timedelta


class SmartStudyPlanner:
    def __init__(self, root):
        self.root = root
        self.root.title("AI-Based Smart Study Planner")
        self.root.geometry("1050x760")
        self.root.minsize(900, 650)

        self.subjects = []

        # Dark presentation theme: high contrast for classroom projection.
        self.root.configure(bg="#101827")
        style = ttk.Style()
        style.theme_use("clam")

        self.colors = {
            "background": "#101827",
            "panel": "#1B2A41",
            "field": "#26364F",
            "accent": "#20B8A8",
            "accent_hover": "#159889",
            "text": "#F4F7FB",
            "muted": "#C3CEDD",
            "selected": "#176B70",
        }

        style.configure(
            ".", background=self.colors["background"],
            foreground=self.colors["text"], font=("Arial", 10)
        )
        style.configure(
            "TFrame", background=self.colors["background"]
        )
        style.configure(
            "TLabelframe", background=self.colors["panel"],
            bordercolor="#38506D", relief="solid"
        )
        style.configure(
            "TLabelframe.Label", background=self.colors["panel"],
            foreground="#62E6D2", font=("Arial", 10, "bold")
        )
        style.configure(
            "TLabel", background=self.colors["background"],
            foreground=self.colors["text"]
        )
        style.configure(
            "TEntry", fieldbackground=self.colors["field"],
            foreground=self.colors["text"], insertcolor=self.colors["text"],
            bordercolor="#526783", lightcolor="#526783",
            darkcolor="#526783", padding=6
        )
        style.configure(
            "TCombobox", fieldbackground=self.colors["field"],
            background=self.colors["field"], foreground=self.colors["text"],
            arrowcolor=self.colors["text"], padding=5
        )
        style.map(
            "TCombobox",
            fieldbackground=[("readonly", self.colors["field"])],
            foreground=[("readonly", self.colors["text"])]
        )
        style.configure(
            "TButton", background=self.colors["accent"],
            foreground="#071923", font=("Arial", 10, "bold"),
            padding=(10, 7), borderwidth=0
        )
        style.map(
            "TButton",
            background=[("active", self.colors["accent_hover"]),
                        ("pressed", self.colors["accent_hover"])],
            foreground=[("disabled", "#8793A3")]
        )
        style.configure(
            "Treeview", background=self.colors["field"],
            fieldbackground=self.colors["field"],
            foreground=self.colors["text"], rowheight=30,
            bordercolor="#38506D"
        )
        style.configure(
            "Treeview.Heading", background="#314761",
            foreground="#FFFFFF", font=("Arial", 10, "bold"),
            padding=7
        )
        style.map(
            "Treeview",
            background=[("selected", self.colors["selected"])],
            foreground=[("selected", "#FFFFFF")]
        )
        style.configure(
            "Vertical.TScrollbar",
            background="#314761", troughcolor=self.colors["panel"],
            arrowcolor=self.colors["text"]
        )

        title = ttk.Label(
            root, text="SMART STUDY PLANNER",
            font=("Arial", 20, "bold")
        )
        title.pack(pady=12)

        settings = ttk.LabelFrame(root, text="Study Preferences", padding=10)
        settings.pack(fill="x", padx=15, pady=5)

        ttk.Label(settings, text="Available study hours per day:").grid(
            row=0, column=0, sticky="w", padx=5, pady=5
        )
        self.hours_entry = ttk.Entry(settings, width=12)
        self.hours_entry.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(settings, text="Preferred study start time (HH:MM):").grid(
            row=0, column=2, sticky="w", padx=5, pady=5
        )
        self.start_entry = ttk.Entry(settings, width=12)
        self.start_entry.insert(0, "16:00")
        self.start_entry.grid(row=0, column=3, padx=5, pady=5)

        ttk.Label(settings, text="Break after each subject (minutes):").grid(
            row=0, column=4, sticky="w", padx=5, pady=5
        )
        self.break_entry = ttk.Entry(settings, width=10)
        self.break_entry.insert(0, "10")
        self.break_entry.grid(row=0, column=5, padx=5, pady=5)

        subject_box = ttk.LabelFrame(root, text="Enter Subject Details", padding=10)
        subject_box.pack(fill="x", padx=15, pady=7)

        ttk.Label(subject_box, text="Subject name:").grid(row=0, column=0, padx=5, pady=5)
        self.subject_entry = ttk.Entry(subject_box, width=18)
        self.subject_entry.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(subject_box, text="Topic / Chapter:").grid(row=0, column=2, padx=5, pady=5)
        self.topic_entry = ttk.Entry(subject_box, width=20)
        self.topic_entry.grid(row=0, column=3, padx=5, pady=5)

        ttk.Label(subject_box, text="Priority:").grid(row=0, column=4, padx=5, pady=5)
        self.priority_box = ttk.Combobox(
            subject_box, values=["High", "Medium", "Low"],
            state="readonly", width=12
        )
        self.priority_box.set("Medium")
        self.priority_box.grid(row=0, column=5, padx=5, pady=5)

        ttk.Label(subject_box, text="Exam date (YYYY-MM-DD):").grid(
            row=1, column=0, padx=5, pady=5
        )
        self.exam_entry = ttk.Entry(subject_box, width=18)
        self.exam_entry.grid(row=1, column=1, padx=5, pady=5)

        ttk.Button(subject_box, text="Add Subject", command=self.add_subject).grid(
            row=1, column=3, padx=5, pady=5
        )
        ttk.Button(subject_box, text="Remove Selected", command=self.remove_subject).grid(
            row=1, column=4, columnspan=2, padx=5, pady=5
        )

        list_box = ttk.LabelFrame(root, text="Subjects Added", padding=8)
        list_box.pack(fill="x", padx=15, pady=5)

        columns = ("subject", "topic", "priority", "exam")
        self.subject_table = ttk.Treeview(
            list_box, columns=columns, show="headings", height=5
        )
        self.subject_table.heading("subject", text="Subject")
        self.subject_table.heading("topic", text="Topic / Chapter")
        self.subject_table.heading("priority", text="Priority")
        self.subject_table.heading("exam", text="Examination Date")
        self.subject_table.column("subject", width=180)
        self.subject_table.column("topic", width=280)
        self.subject_table.column("priority", width=120)
        self.subject_table.column("exam", width=180)
        self.subject_table.pack(fill="x")

        actions = ttk.Frame(root)
        actions.pack(pady=8)
        ttk.Button(
            actions, text="Generate Study Timetable",
            command=self.generate_plan
        ).pack(side="left", padx=8)
        ttk.Button(
            actions, text="Clear All",
            command=self.clear_all
        ).pack(side="left", padx=8)

        output_box = ttk.LabelFrame(root, text="Generated Study Plan", padding=8)
        output_box.pack(fill="both", expand=True, padx=15, pady=5)

        self.output = tk.Text(
            output_box, height=16, wrap="word", font=("Consolas", 10),
            bg="#0B1220", fg="#EAF2FF", insertbackground="#FFFFFF",
            selectbackground="#176B70", selectforeground="#FFFFFF",
            relief="flat", padx=10, pady=10
        )
        scrollbar = ttk.Scrollbar(output_box, orient="vertical", command=self.output.yview)
        self.output.configure(yscrollcommand=scrollbar.set)
        self.output.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    def add_subject(self):
        subject = self.subject_entry.get().strip()
        topic = self.topic_entry.get().strip()
        priority = self.priority_box.get().strip()
        exam_text = self.exam_entry.get().strip()

        if not subject or not topic or not exam_text:
            messagebox.showerror(
                "Missing Details",
                "Please enter subject name, topic and examination date."
            )
            return

        try:
            exam_date = datetime.strptime(exam_text, "%Y-%m-%d").date()
        except ValueError:
            messagebox.showerror(
                "Invalid Date", "Enter the examination date in YYYY-MM-DD format."
            )
            return

        weights = {"high": 3, "medium": 2, "low": 1}
        self.subjects.append({
            "subject": subject,
            "topic": topic,
            "priority": priority,
            "weight": weights[priority.lower()],
            "exam_date": exam_date
        })

        self.subject_table.insert(
            "", "end",
            values=(subject, topic, priority, exam_date.strftime("%d-%m-%Y"))
        )

        self.subject_entry.delete(0, "end")
        self.topic_entry.delete(0, "end")
        self.exam_entry.delete(0, "end")
        self.priority_box.set("Medium")

    def remove_subject(self):
        selected = self.subject_table.selection()
        if not selected:
            messagebox.showinfo("Select Subject", "Select a subject to remove.")
            return

        # Treeview rows are kept in the same order as the subjects list.
        indexes = sorted(
            [self.subject_table.index(item) for item in selected],
            reverse=True
        )
        for index in indexes:
            self.subjects.pop(index)
        for item in selected:
            self.subject_table.delete(item)

    def generate_plan(self):
        if not self.subjects:
            messagebox.showerror("No Subjects", "Please add at least one subject.")
            return

        try:
            total_hours = float(self.hours_entry.get())
            break_minutes = int(self.break_entry.get())
            start_time = datetime.strptime(
                self.start_entry.get().strip(), "%H:%M"
            )
            if total_hours <= 0 or break_minutes < 0:
                raise ValueError
        except ValueError:
            messagebox.showerror(
                "Invalid Preferences",
                "Enter positive study hours, a non-negative break duration, "
                "and start time in HH:MM format."
            )
            return

        total_minutes = round(total_hours * 60)
        total_weight = sum(item["weight"] for item in self.subjects)

        # Allocate all available study minutes according to priority.
        allocations = []
        used_minutes = 0
        for item in self.subjects:
            minutes = round(total_minutes * item["weight"] / total_weight)
            allocations.append(minutes)
            used_minutes += minutes

        # Correct rounding so allocated study time equals available study time.
        allocations[0] += total_minutes - used_minutes

        # Subjects with the nearest examination dates are scheduled first.
        ordered = sorted(
            zip(self.subjects, allocations),
            key=lambda pair: pair[0]["exam_date"]
        )

        current_time = start_time
        self.output.delete("1.0", "end")
        self.output.insert("end", "AI-BASED SMART STUDY PLANNER\n")
        self.output.insert("end", "=" * 78 + "\n")
        self.output.insert(
            "end",
            f"Available study time: {total_hours:.2f} hours | "
            f"Preferred start: {start_time.strftime('%H:%M')} | "
            f"Break: {break_minutes} minutes\n\n"
        )
        self.output.insert("end", "DAILY STUDY TIMETABLE\n")
        self.output.insert("end", "-" * 78 + "\n")

        for index, (item, allocated) in enumerate(ordered):
            # Divide each subject's allocated time into learning and revision.
            revision_minutes = max(1, round(allocated * 0.20)) if allocated > 0 else 0
            study_minutes = allocated - revision_minutes
            if study_minutes < 0:
                study_minutes = 0
                revision_minutes = allocated

            study_end = current_time + timedelta(minutes=study_minutes)
            self.output.insert(
                "end",
                f"{current_time.strftime('%H:%M')} - {study_end.strftime('%H:%M')}  "
                f"STUDY: {item['subject']} | {item['topic']} "
                f"({study_minutes} min, {item['priority']} priority)\n"
            )
            current_time = study_end

            revision_end = current_time + timedelta(minutes=revision_minutes)
            self.output.insert(
                "end",
                f"{current_time.strftime('%H:%M')} - {revision_end.strftime('%H:%M')}  "
                f"REVISION: {item['subject']} | {item['topic']} "
                f"({revision_minutes} min)\n"
            )
            current_time = revision_end

            if index < len(ordered) - 1 and break_minutes > 0:
                break_end = current_time + timedelta(minutes=break_minutes)
                self.output.insert(
                    "end",
                    f"{current_time.strftime('%H:%M')} - {break_end.strftime('%H:%M')}  "
                    f"BREAK ({break_minutes} min)\n"
                )
                current_time = break_end

        self.output.insert("end", "\n" + "-" * 78 + "\n")
        self.output.insert(
            "end",
            f"Total study + revision time: {total_minutes} minutes "
            f"({total_hours:.2f} hours)\n"
        )
        self.output.insert(
            "end",
            f"Total break time: {break_minutes * max(0, len(ordered) - 1)} minutes\n"
        )
        self.output.insert(
            "end",
            f"Timetable ends at: {current_time.strftime('%H:%M')}\n"
        )

        self.output.insert("end", "\nREVISION SCHEDULE BEFORE EXAMINATIONS\n")
        self.output.insert("end", "-" * 78 + "\n")
        today = datetime.now().date()
        for item, allocated in ordered:
            revision_date = item["exam_date"] - timedelta(days=1)
            if revision_date < today:
                note = "Exam date is today or has passed; revise as soon as possible."
            else:
                note = f"Final revision date: {revision_date.strftime('%d-%m-%Y')}"
            self.output.insert(
                "end",
                f"{item['subject']} - {item['topic']} | "
                f"Exam: {item['exam_date'].strftime('%d-%m-%Y')} | {note}\n"
            )

        self.output.insert(
            "end",
            "\nPlanning method: High = 3, Medium = 2, Low = 1. "
            "Study time is allocated in proportion to priority. "
            "Each subject's allocated time is divided into study and revision.\n"
        )
        self.output.insert(
            "end",
            "Study Planner Generated Successfully! Follow the timetable "
            "and revise regularly.\n"
        )

    def clear_all(self):
        self.subjects.clear()
        for item in self.subject_table.get_children():
            self.subject_table.delete(item)
        self.output.delete("1.0", "end")
        self.hours_entry.delete(0, "end")
        self.start_entry.delete(0, "end")
        self.start_entry.insert(0, "16:00")
        self.break_entry.delete(0, "end")
        self.break_entry.insert(0, "10")


if __name__ == "__main__":
    root = tk.Tk()
    app = SmartStudyPlanner(root)
    root.mainloop()

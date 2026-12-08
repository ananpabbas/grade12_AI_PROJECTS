def smart_study_planner():

    print("=" * 45)
    print("       SMART STUDY PLANNER")
    print("=" * 45)

    subjects = []

    total_hours = float(input("\nEnter available study hours per day: "))

    n = int(input("Enter number of subjects: "))

    # Collect subject details
    for i in range(n):

        print("\nEnter details for Subject", i + 1)

        subject = input("Enter subject name: ")
        topic = input("Enter topic or chapter name: ")

        print("Priority Levels: High / Medium / Low")
        priority = input("Enter priority: ").lower()

        while priority not in ["high", "medium", "low"]:
            print("Invalid priority! Enter High, Medium or Low.")
            priority = input("Enter priority: ").lower()

        # Assign priority weight
        if priority == "high":
            weight = 3
        elif priority == "medium":
            weight = 2
        else:
            weight = 1

        subjects.append({
            "subject": subject,
            "topic": topic,
            "priority": priority,
            "weight": weight
        })

    # Calculate total priority weight
    total_weight = sum(s["weight"] for s in subjects)

    # Generate study timetable
    print("\n" + "=" * 55)
    print("             YOUR STUDY TIMETABLE")
    print("=" * 55)

    print("{:<18} {:<18} {:<10} {:<10}".format(
        "Subject", "Topic", "Priority", "Hours"))

    print("-" * 55)

    allocated_hours = 0

    for s in subjects:

        study_time = (s["weight"] / total_weight) * total_hours

        allocated_hours += study_time

        print("{:<18} {:<18} {:<10} {:.2f}".format(
            s["subject"],
            s["topic"],
            s["priority"].capitalize(),
            study_time
        ))

    print("-" * 55)

    print("Total Available Hours:", total_hours)
    print("Total Allocated Hours:", round(allocated_hours, 2))

    print("\nStudy Planner Generated Successfully!")
    print("Follow your timetable and revise regularly.")

# Function call
smart_study_planner()

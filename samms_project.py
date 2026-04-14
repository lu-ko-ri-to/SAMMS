# ==============================
# SAMSS - Student Academic Management System (Improved Version)
# ==============================

import json

students = {}

# ==============================
# FILE HANDLING
# ==============================
def load_from_file():
    global students
    try:
        with open("students.json", "r") as file:
            students = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        students = {}

def save_to_file():
    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)

# ==============================
# GRADE FUNCTIONS
# ==============================
def calculate_average(grades):
    if not grades:
        return 0
    total = sum(g.get("score", 0) for g in grades)
    return total / len(grades)

def get_letter_grade(score):
    if score >= 85:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 60:
        return "C"
    elif score >= 50:
        return "D"
    else:
        return "F"

# ==============================
# WARNING SYSTEM
# ==============================
def check_warning(student):
    warnings = []

    avg = calculate_average(student.get("grades", []))
    attendance = student.get("attendance", 0)
    fee_balance = student.get("fee_balance", 0)

    if avg < 50:
        warnings.append("Low academic performance")
    if attendance < 75:
        warnings.append("Low attendance")
    if fee_balance > 0:
        warnings.append("Fee balance pending")

    return warnings

def determine_status(warnings):
    if not warnings:
        return "GOOD STANDING"
    elif "Low academic performance" in warnings:
        return "ACADEMIC WARNING"
    elif "Low attendance" in warnings:
        return "ATTENDANCE WARNING"
    elif "Fee balance pending" in warnings:
        return "FINANCIAL WARNING"
    else:
        return "WARNING"

# ==============================
# CORE FUNCTIONS
# ==============================
def register_student():
    student_id = input("Enter Student ID: ").strip().upper()

    if student_id in students:
        print("Error: Student ID already exists.")
        return

    name = input("Enter Student Name: ").strip()
    course = input("Enter Course: ").strip()

    students[student_id] = {
        "name": name,
        "course": course,
        "grades": [],
        "attendance": 0,
        "fee_balance": 0
    }

    save_to_file()
    print("Student registered successfully.")

# ==============================
def record_academic_data():
    student_id = input("Enter Student ID: ").strip().upper()

    if student_id not in students:
        print("Student not found.")
        return

    # Units validation
    while True:
        try:
            num_units = int(input("Enter number of units (3-8): "))
            if 3 <= num_units <= 8:
                break
            print("Units must be between 3 and 8.")
        except ValueError:
            print("Invalid input.")

    unit_list = []

    for i in range(num_units):
        # Unit name
        while True:
            unit = input(f"Unit {i+1} name: ").strip()
            if unit:
                break
            print("Unit name cannot be blank.")

        # Score
        while True:
            try:
                score = float(input("Score (0-100): "))
                if 0 <= score <= 100:
                    break
                print("Score must be 0–100.")
            except ValueError:
                print("Invalid input.")

        unit_list.append({"unit": unit, "score": score})

    # Attendance
    while True:
        try:
            attendance = float(input("Attendance (%): "))
            if 0 <= attendance <= 100:
                break
            print("Attendance must be 0–100.")
        except ValueError:
            print("Invalid input.")

    # Prevent overwriting unintentionally
    choice = input("Overwrite previous grades? (y/n): ").lower()
    if choice == "y":
        students[student_id]["grades"] = unit_list
    else:
        students[student_id]["grades"].extend(unit_list)

    students[student_id]["attendance"] = attendance

    save_to_file()
    print("Academic data recorded successfully.")

# ==============================
def update_fees():
    student_id = input("Enter Student ID: ").strip().upper()

    if student_id not in students:
        print("Student not found.")
        return

    while True:
        try:
            fee = float(input("Enter Fee Balance: "))
            if fee < 0:
                print("Fee cannot be negative.")
            else:
                students[student_id]["fee_balance"] = fee
                save_to_file()
                print("Fee updated successfully.")
                break
        except ValueError:
            print("Invalid input.")

# ==============================
def display_student():
    student_id = input("Enter Student ID: ").strip().upper()

    if student_id not in students:
        print("Student not found.")
        return

    student = students[student_id]
    grades = student.get("grades", [])

    avg = calculate_average(grades)
    warnings = check_warning(student)
    status = determine_status(warnings)

    print("\n===== STUDENT REPORT =====")
    print("ID:", student_id)
    print("Name:", student["name"])
    print("Course:", student["course"])

    print("\nUnits and Scores:")
    if not grades:
        print("No grades recorded.")
    else:
        for g in grades:
            letter = get_letter_grade(g["score"])
            print(f"{g['unit']}: {g['score']} ({letter})")

    print("Average:", round(avg, 2))
    print("Attendance:", student.get("attendance", 0), "%")
    print("Fee Balance:", student.get("fee_balance", 0), "KES")
    print("Status:", status)

    if warnings:
        for w in warnings:
            print("Warning:", w)

    # Save report per student (clean)
    with open(f"{student_id}_report.txt", "w") as file:
        file.write(f"Student ID: {student_id}\n")
        file.write(f"Name: {student['name']}\n")
        file.write(f"Course: {student['course']}\n")
        file.write("Units and Scores:\n")

        if not grades:
            file.write("No grades recorded.\n")
        else:
            for g in grades:
                letter = get_letter_grade(g["score"])
                file.write(f"{g['unit']}: {g['score']} ({letter})\n")

        file.write(f"Average: {round(avg,2)}\n")
        file.write(f"Attendance: {student.get('attendance',0)}%\n")
        file.write(f"Fee Balance: {student.get('fee_balance',0)} KES\n")
        file.write(f"Status: {status}\n")

        if warnings:
            for w in warnings:
                file.write(f"Warning: {w}\n")

    print("Report saved successfully.")

    
# ==============================
def find_student():
    student_id = input("Enter Student ID: ").strip().upper()

    if student_id in students:
        print("Student found:", students[student_id]["name"])
    else:
        print("Student not found.")

# ==============================
def update_student():
    student_id = input("Enter Student ID: ").strip().upper()

    if student_id not in students:
        print("Student not found.")
        return

    student = students[student_id]

    print("\nCurrent Info:")
    print(student)

    name = input("New name: ").strip()
    if name:
        student["name"] = name

    course = input("New course: ").strip()
    if course:
        student["course"] = course

    fee_input = input("New fee balance: ").strip()
    if fee_input:
        try:
            fee = float(fee_input)
            if fee >= 0:
                student["fee_balance"] = fee
        except ValueError:
            print("Invalid fee input.")

    save_to_file()
    print("Student updated successfully.")

# ==============================
def main():
    load_from_file()

    while True:
        print("\n===== SAMSS MENU =====")
        print("1. Register Student")
        print("2. Record Academic Data")
        print("3. Update Fees")
        print("4. Display Student Report")
        print("5. Search Student")
        print("6. Update Student")
        print("7. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            register_student()
        elif choice == "2":
            record_academic_data()
        elif choice == "3":
            update_fees()
        elif choice == "4":
            display_student()
        elif choice == "5":
            find_student()
        elif choice == "6":
            update_student()
        elif choice == "7":
            print("Exiting system...")
            break
        else:
            print("Invalid choice.")

# ==============================
if __name__ == "__main__":
    main()
import os

GRADES_FILE = "grades.txt"

def load_grades():
    students = []
    if os.path.exists(GRADES_FILE):
        with open(GRADES_FILE, "r", encoding="utf-8") as f:
            for line in f:
                parts = line.strip().split(",")
                if len(parts) == 2:
                    students.append({"name": parts[0], "grade": float(parts[1])})
    return students

def save_grades(students):
    with open(GRADES_FILE, "w", encoding="utf-8") as f:
        for student in students:
            f.write(f"{student['name']},{student['grade']}\n")

def add_student(students):
    name = input("Enter student name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return
    try:
        grade = float(input("Enter student grade (0-100): "))
        if not 0 <= grade <= 100:
            print("Grade must be between 0 and 100.")
            return
        students.append({"name": name, "grade": grade})
        save_grades(students)
        print(f"Record for {name} saved successfully!")
    except ValueError:
        print("Please enter a valid numeric grade.")

def show_report(students):
    if not students:
        print("No records found.")
        return
    
    print("\n--- Students Report ---")
    total = 0
    for s in students:
        print(f"Name: {s['name']} | Grade: {s['grade']}")
        total += s['grade']
    
    average = total / len(students)
    print(f"Total Students: {len(students)}")
    print(f"Class Average: {average:.2f}")

def student_tracker():
    students = load_grades()
    while True:
        print("\n1. Add New Student")
        print("2. View Report")
        print("3. Exit")
        
        choice = input("Choose an option (1-3): ").strip()
        if choice == "1":
            add_student(students)
        elif choice == "2":
            show_report(students)
        elif choice == "3":
            print("Exiting program.")
            break
        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    student_tracker()
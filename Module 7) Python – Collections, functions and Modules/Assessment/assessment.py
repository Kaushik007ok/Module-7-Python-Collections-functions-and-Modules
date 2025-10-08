#  Student Attendance Management System

students = {}

# Function to mark attendance
def mark_attendance():
    roll = input("Enter Roll Number: ")
    name = input("Enter Student Name: ")
    course = input("Enter Course: ")
    date = input("Enter Date (YYYY-MM-DD): ")
    status = input("Enter Attendance (P/A): ").upper()

    if roll not in students:
        students[roll] = {"name": name, "course": course, "attendance": []}
    
    # check duplicate entry
    for rec in students[roll]["attendance"]:
        if rec["date"] == date:
            print(" Attendance already marked for this date!")
            return
    
    students[roll]["attendance"].append({"date": date, "status": status})
    print(f" Attendance marked for {name} ({roll})")

# Function to generate report for single student
def student_report():
    roll = input("Enter Roll Number: ")
    if roll not in students:
        print(" Student not found!")
        return

    info = students[roll]
    print(f"\nAttendance Report for {info['name']} ({roll}) - {info['course']}")
    present = sum(1 for rec in info["attendance"] if rec["status"] == "P")
    total = len(info["attendance"])
    absent = total - present
    percentage = (present / total * 100) if total > 0 else 0

    print(f"Total Days: {total}, Present: {present}, Absent: {absent}")
    print(f"Attendance Percentage: {percentage:.2f}%")

    if percentage < 75:
        print(" Student is a DEFAULTER (<75%).")

# Function to generate full class report
def class_report():
    print("\n--- Full Class Attendance Report ---")
    for roll, info in students.items():
        present = sum(1 for rec in info["attendance"] if rec["status"] == "P")
        total = len(info["attendance"])
        percentage = (present / total * 100) if total > 0 else 0
        status = "DEFAULTER" if percentage < 75 else "OK"
        print(f"{info['name']} ({roll}) - {percentage:.2f}% - {status}")

# Main menu
def main():
    while True:
        print("\n--- EduTrack Menu ---")
        print("1. Mark Attendance")
        print("2. Student Report")
        print("3. Class Report")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            mark_attendance()
        elif choice == "2":
            student_report()
        elif choice == "3":
            class_report()
        elif choice == "4":
            print("Exiting EduTrack... Goodbye!")
            break
        else:
            print(" Invalid choice, try again.")

# Run program
main()

import os

FILE_NAME = "attendance_data.txt"


def menu():
    print("\n" + "=" * 70)
    print("            ATTENDANCE STATUS CHECKER")
    print("=" * 70)
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Statistics")
    print("7. Exit")
    print("=" * 70)


def calculate_percentage(total, attended):
    return round((attended / total) * 100, 2)


def calculate_status(percentage):
    if percentage >= 75:
        return "Eligible"
    return "Not Eligible"


def add_student():

    print("\nADD STUDENT")

    name = input("Enter Student Name : ").strip()
    roll = input("Enter Roll Number : ").strip()

    while True:

        try:

            total = int(input("Enter Total Classes : "))
            attended = int(input("Enter Attended Classes : "))

            if total <= 0:
                print("Total classes must be greater than 0")
                continue

            if attended < 0:
                print("Attended classes cannot be negative")
                continue

            if attended > total:
                print("Attended classes cannot be greater than total classes")
                continue

            break

        except ValueError:
            print("Please enter numbers only.")

    percentage = calculate_percentage(total, attended)
    status = calculate_status(percentage)

    with open(FILE_NAME, "a") as file:
        file.write(
            f"{name},{roll},{total},{attended},{percentage},{status}\n"
        )

    print("\nStudent Added Successfully")
    print("Attendance :", percentage, "%")
    print("Status :", status)


def view_students():

    print("\nALL STUDENT RECORDS\n")

    if not os.path.exists(FILE_NAME):
        print("No records found.")
        return

    with open(FILE_NAME, "r") as file:
        records = file.readlines()

    if len(records) == 0:
        print("No records available.")
        return

    print("-" * 95)
    print(f"{'Name':<20}{'Roll':<15}{'Total':<10}{'Attend':<10}{'Percent':<12}{'Status'}")
    print("-" * 95)

    for record in records:

        record = record.strip()

        if record == "":
            continue

        data = record.split(",")

        if len(data) != 6:
            print("Invalid Record:", record)
            continue

        print(f"{data[0]:<20}{data[1]:<15}{data[2]:<10}{data[3]:<10}{data[4]:<12}{data[5]}")


def search_student():

    roll = input("\nEnter Roll Number : ").strip()

    if not os.path.exists(FILE_NAME):
        print("No records found.")
        return

    found = False

    with open(FILE_NAME, "r") as file:

        for record in file:

            record = record.strip()

            if record == "":
                continue

            data = record.split(",")

            if len(data) != 6:
                continue

            if data[1].strip() == roll:

                found = True

                print("\nStudent Found")
                print("--------------------------")
                print("Name :", data[0])
                print("Roll :", data[1])
                print("Total Classes :", data[2])
                print("Attended :", data[3])
                print("Percentage :", data[4])
                print("Status :", data[5])

    if not found:
        print("Student not found.")

def update_student():

    roll = input("\nEnter Roll Number to Update : ")

    if not os.path.exists(FILE_NAME):
        print("No records found.")
        return

    updated_records = []
    found = False

    with open(FILE_NAME, "r") as file:

        for record in file:

            record = record.strip()

            if record == "":
                continue

            data = record.split(",")

            if len(data) != 6:
                continue

            if data[1] == roll:

                found = True

                print("\nEnter New Details")

                name = input("Student Name : ")

                while True:

                    try:

                        total = int(input("Total Classes : "))
                        attended = int(input("Attended Classes : "))

                        if total <= 0:
                            print("Total must be greater than 0")
                            continue

                        if attended < 0:
                            print("Attended cannot be negative")
                            continue

                        if attended > total:
                            print("Attended cannot exceed Total")
                            continue

                        break

                    except ValueError:
                        print("Enter numbers only.")

                percentage = calculate_percentage(total, attended)
                status = calculate_status(percentage)

                updated_records.append(
                    f"{name},{roll},{total},{attended},{percentage},{status}\n"
                )

            else:

                updated_records.append(record + "\n")

    if found:

        with open(FILE_NAME, "w") as file:
            file.writelines(updated_records)

        print("\nRecord Updated Successfully.")

    else:
        print("Student not found.")


def delete_student():

    roll = input("\nEnter Roll Number to Delete : ")

    if not os.path.exists(FILE_NAME):
        print("No records found.")
        return

    records = []
    found = False

    with open(FILE_NAME, "r") as file:

        for record in file:

            record = record.strip()

            if record == "":
                continue

            data = record.split(",")

            if len(data) != 6:
                continue

            if data[1] == roll:

                found = True

            else:

                records.append(record + "\n")

    if found:

        with open(FILE_NAME, "w") as file:
            file.writelines(records)

        print("Record Deleted Successfully.")

    else:
        print("Student not found.")


def statistics():

    if not os.path.exists(FILE_NAME):
        print("No records found.")
        return

    with open(FILE_NAME, "r") as file:
        records = file.readlines()

    if len(records) == 0:
        print("No records available.")
        return

    eligible = 0
    not_eligible = 0
    total_percentage = 0
    total_students = 0

    for record in records:

        record = record.strip()

        if record == "":
            continue

        data = record.split(",")

        if len(data) != 6:
            continue

        total_students += 1

        percentage = float(data[4])

        total_percentage += percentage

        if data[5].strip() == "Eligible":
            eligible += 1
        else:
            not_eligible += 1

    if total_students > 0:
        average = round(total_percentage / total_students, 2)
    else:
        average = 0

    print("\n========== STATISTICS ==========")
    print("Total Students :", total_students)
    print("Eligible :", eligible)
    print("Not Eligible :", not_eligible)
    print("Average Attendance :", average, "%")


while True:

    menu()

    choice = input("Enter Your Choice : ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        statistics()

    elif choice == "7":

        print("\nThank you for using Attendance Status Checker.")
        break

    else:

        print("Invalid Choice. Please select from 1 to 7.")
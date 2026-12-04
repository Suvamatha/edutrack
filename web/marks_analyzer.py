STUDENTS_FILE = "students.csv"

students = []


def load_students():
    try:
        with open(STUDENTS_FILE, "r") as file:
            lines = file.readlines()
    except FileNotFoundError:
        return

    for line in lines[1:]:
        parts = line.strip().split(",")

        if len(parts) != 2:
            continue

        try:
            marks = float(parts[1])
        except ValueError:
            continue

        students.append({"name": parts[0], "marks": marks})


def save_students():
    with open(STUDENTS_FILE, "w") as file:
        file.write("name,marks\n")
        for student in students:
            file.write(f"{student['name']},{student['marks']}\n")


def get_all_marks():
    all_marks = []
    for student in students:
        all_marks.append(student["marks"])
    return all_marks


def get_marks(student):
    return student["marks"]


def average(numbers):
    return sum(numbers) / len(numbers)


def median(numbers):
    sorted_numbers = sorted(numbers)
    count = len(sorted_numbers)
    middle = count // 2

    if count % 2 == 1:
        return sorted_numbers[middle]
    return (sorted_numbers[middle - 1] + sorted_numbers[middle]) / 2


def add_student(name, marks):
    students.append({"name": name, "marks": marks})
    save_students()
    print("Student added")


def show_students():
    if not students:
        print("No students yet")
        return

    for student in students:
        print(f"{student['name']}: {student['marks']}")


def show_statistics():
    if not students:
        print("No students yet")
        return

    marks = get_all_marks()
    print("Count:", len(marks))
    print("Average:", round(average(marks), 2))
    print("Median:", median(marks))
    print("Highest:", max(marks))
    print("Lowest:", min(marks))


def show_ranking():
    if not students:
        print("No students yet")
        return

    ranked = sorted(students, key=get_marks, reverse=True)
    rank = 1
    for student in ranked:
        print(f"{rank}. {student['name']} - {student['marks']}")
        rank += 1


def show_above_average():
    if not students:
        print("No students to show")
        return
    
    avg = average(get_all_marks())
    ranked = sorted(students, key=get_marks, reverse=True)

    rank = 1
    found = 0

    if found == 0:
        print("No student is above the avg")

    for student in ranked:
        if student["marks"] > avg:
            found+=1
            print(f"{rank}. {student['name']} - {student['marks']}")
            rank +=1
def main():
    load_students()

    while True:
        choice = input(
            "\n--- Student Marks Analyzer ---\n"
            "1. Add student\n"
            "2. Show students\n"
            "3. Show statistics\n"
            "4. Show ranking\n"
            "5. Show above average\n"
            "e. Exit\n"
            "Enter your choice: "
        ).strip().lower()

        if choice == "e":
            print("Good Bye")
            break
        elif choice == "1":
            name = input("Student name: ").strip()
            if name == "":
                print("Name can't be empty")
            elif "," in name:
                print("Name can't contain a comma")
            else:
                try:
                    marks = float(input("Marks (0 to 100): "))
                    if marks < 0 or marks > 100:
                        print("Marks must be between 0 and 100")
                    else:
                        add_student(name, marks)
                except ValueError:
                    print("Please enter a valid number")
        elif choice == "2":
            show_students()
        elif choice == "3":
            show_statistics()
        elif choice == "4":
            show_ranking()
        elif choice == "5":
            show_above_average()
        else:
            print("Invalid choice")


main()
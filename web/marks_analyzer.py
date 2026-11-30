# students = [
#     {"name": "Ram", "marks": 78},
#     {"name": "Sita", "marks": 92},
#     {"name": "Hari", "marks": 65},
#     {"name": "Gita", "marks": 85},
#     {"name": "Bikash", "marks": 55},
# ]


# def get_all_marks():
#     all_marks = []
#     for student in students:
#         all_marks.append(student["marks"])
#     return all_marks


# def get_marks(student):
#     return student["marks"]


# def average(numbers):
#     return sum(numbers) / len(numbers)


# def median(numbers):
#     sorted_numbers = sorted(numbers)
#     count = len(sorted_numbers)
#     middle = count // 2

#     if count % 2 == 1:
#         return sorted_numbers[middle]
#     return (sorted_numbers[middle - 1] + sorted_numbers[middle]) / 2


# def add_student(name, marks):
#     students.append({"name": name, "marks": marks})
#     print("Student added")


# def show_students():
#     if not students:
#         print("No students yet")
#         return

#     for student in students:
#         print(f"{student['name']}: {student['marks']}")


# def show_statistics():
#     if not students:
#         print("No students yet")
#         return

#     marks = get_all_marks()
#     print("Count:", len(marks))
#     print("Average:", round(average(marks), 2))
#     print("Median:", median(marks))
#     print("Highest:", max(marks))
#     print("Lowest:", min(marks))


# def show_ranking():
#     if not students:
#         print("No students yet")
#         return

#     ranked = sorted(students, key=get_marks, reverse=True)
#     rank = 1
#     for student in ranked:
#         print(f"{rank}. {student['name']} - {student['marks']}")
#         rank = rank + 1


# def main():
#     while True:
#         choice = input(
#             "\n--- Student Marks Analyzer ---\n"
#             "1. Add student\n"
#             "2. Show students\n"
#             "3. Show statistics\n"
#             "4. Show ranking\n"
#             "e. Exit\n"
#             "Enter your choice: "
#         ).strip().lower()

#         if choice == "e":
#             print("Good Bye")
#             break
#         elif choice == "1":
#             name = input("Student name: ").strip()
#             if name == "":
#                 print("Name can't be empty")
#             else:
#                 try:
#                     marks = float(input("Marks (0 to 100): "))
#                     if marks < 0 or marks > 100:
#                         print("Marks must be between 0 and 100")
#                     else:
#                         add_student(name, marks)
#                 except ValueError:
#                     print("Please enter a valid number")
#         elif choice == "2":
#             show_students()
#         elif choice == "3":
#             show_statistics()
#         elif choice == "4":
#             show_ranking()
#         else:
#             print("Invalid choice")


# main()

students = [
    {"name": "Ram", "marks": 78},
    {"name": "Sita", "marks": 92},
    {"name": "Hari", "marks": 65},
    {"name": "Gita", "marks": 85},
    {"name": "Bikash", "marks": 55},
]

def show_all_marks():
    all_marks = []
    for student in students:
        all_marks.append(student["marks"])
    return all_marks

def show_marks(students):
    return students["marks"]

def average(number):
    return sum(number) / len(number)

def median(number):
    sorted_number = sorted(number)
    count = len(sorted) 
    middle = count // 2

    if middle % 2 == 1:
        return sorted_number[middle]
    return (sorted_number[middle] + sorted_number[middle + 1]) / 2

def add_student(name, marks):
    students.append({"name": name, "marks": marks})
    print("Students added!!")

def show_students():
    if not students:
        print("No students yet")
        return
    else:
        for student in students:
            print(f"{student["name"]} : {student["marks"]}")


def show_statistics():
    if not students:
        print("No student yet!!")
        return

    marks = get_all_marks()
    print("avg: ", average(marks))
    print("count:", len(marks))
    print("median:". median(marks))
    print("highest: ", highest(marks))

# import json

# students = []

# STUDENT_FILE = "students.json"


# class Student:
#     def __init__(self, student_id, name, age, course):
#         self.student_id = student_id
#         self.name = name
#         self.age = age
#         self.course = course

#     def to_dict(self):
#         return {
#             "student_id": self.student_id,
#             "name": self.name,
#             "age": self.age,
#             "course": self.course
#         }

#     def display_info(self):
#         print("Student ID:", self.student_id)
#         print("Name:", self.name)
#         print("Age:", self.age)
#         print("Course:", self.course)


# def save_data(data, filename):
#     with open(filename, "w") as file:
#         json.dump(data, file, indent=4)


# def main():
#     student1 = Student(1, "suvam", 22, "flutter")
#     student2 = Student(2,"ABC",21,"pyhton")

#     student1.display_info()
#     student2.display_info()

#     student_data1 = student1.to_dict()
#     student_data2 = student2.to_dict()

#     students.append(student_data1)
#     students.append(student_data2)

#     save_data(students, STUDENT_FILE)

#     print("\nStudent saved successfully!")


# if __name__ == "__main__": 
#     main()

import json
STUDENT_FILE = "s.json"
students = []

class Student:
    def __init__(self, id, name, age, course):
        self.name = name
        self.id = id
        self.age = age
        self.course = course

    def show_student(self):
        print(f"Name: {self.name} \n Age: {self.age} \n Id: {self.id} \n Course: {self.course}")

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "age": self.age,
            "course": self.course
        }

def save_data(data):
    with open(STUDENT_FILE,"w") as file:
        json.dump(data,file, indent=4)


def main():
    student1 = Student(1,"suvam",22,"Python")
    student1.show_student()
    student_data = student1.to_dict()
    save_data(student_data)

main()
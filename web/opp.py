import json
STUDENT_FILE = "students.json"

class Studnets:
    def __init__(self, student_id, name, age, course):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.course = course

    def show_student(self):
        print("Student ID: ", self.student_id)
        print("Name: ", self.name)
        print("Age: ", self.age)
        print("course: ",self.course)

    def to_dict(self):
        return {
            "Student Id" : self.student_id,
            "name: ": self.name,
            "age: ": self.age,
            "course": self.course
        }

def save_data(data, filename):
    with open(filename,"w") as file:
        json.dump(data, file, indent=4)

def main():
    student1 = Studnets(1,"suvam",22,"Python")
    student1.show_student()

    student_data = student1.to_dict()
    save_data(student_data,STUDENT_FILE)

main()
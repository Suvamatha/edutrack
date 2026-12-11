class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def show_info(self):
        print("Name: ", self.name)
        print("age: ", self.age)

class Student(Person):
    def __init__(self,name,age,course):
        super().__init__(name,age)
        self.course = course

    def show_info(self):
        super().show_info()
        print("course: ",self.course)

class Teacher(Person):
    def __init__(self,name,age,subject):
        super().__init__(name,age)
        self.subject = subject

    def show_info(self):
        super().show_info()
        print("Subject: ", self.subject)

def main():
    teacher = Teacher("suvam",21,"pyhton")
    teacher.show_info()

main()
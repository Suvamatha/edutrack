class Person:
    def __init__(self,name,age):
        self.__name = name
        self.__age = age

    def get_age(self):
        return self.__age

    def get_name(self):
        return self.__name

    
    def show_info(self):
        print("Name: ",self.__name)
        print("Age: ",self.__age)

    def set_age(self,new_age):
        if new_age > 0:
            self.__age = new_age
        
        else:
            print("Invlaide age!!")


class Student(Person):
    def __init__(self,name,age,course):
        super().__init__(name,age)
        self.course = course

    def show_student_info(self):
        print("Student Information")
        super().show_info()
        print("Course: ",self.course)

    def check_eligibility(self):
        if self.get_age()>= 18:
            print("Eligible")
        else:
            print("Not Eligible")

    def check_scholarship(self):
        if self.get_age()>= 21:
            print("Eligible for schoolarship")
        else:
            print("Not Eligible for schoolarship")

class Teacher(Person):
    def __init__(self,name,age,subject):
        super().__init__(name,age)
        self.subject = subject

    def show_teacher_info(self):
        print("\nTeacher Information")
        super().show_info()
        print("Subject:", self.subject)


def main():
    student = Student("Suvam",10,"software Enginerring")
    print(student._Person__age)
    teacher = Teacher("Ram", 35,"python")
    student.show_student_info()
    student.check_eligibility()
    student.check_scholarship()
    teacher.show_teacher_info()

main()
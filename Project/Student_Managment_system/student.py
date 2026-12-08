# student_id
# name
# age
# marks


#students---dictionary

# {
#     student_id:Student_object
# }

class Student:
    def __init__(self,student_id,name,age,marks):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.marks = marks

    def display(self):
        print("Student ID:",self.student_id)
        print("Name:",self.name)
        print("Age:",self.age)
        print("Marks:",self.marks)

class StudentManagementsystem:
    def __init__(self):
        self.students={}

    def add_student(self,s):
        self.students[s.student_id]=s
        print("Student added successfully.")

    def show_students(self):
        for i in self.students:
            self.students[i].display()
            print("-------------------")

    def show_student_by_id(self,student_id):
        self.students[student_id].display()

    def update_student(self,student_id,name,age,marks):
        self.students[student_id].name=name
        self.students[student_id].age=age
        self.students[student_id].marks=marks
        print("Student updated successfully.")

    def remove_student(self,student_id):
        del self.students[student_id]
        print("Student removed successfully.")


m=StudentManagementsystem()

s1=Student(1,"Priya",20,85)
s2=Student(2,"Ravi",21,90)

m.add_student(s1)
m.add_student(s2)

# m.update_student(2,"Arun",18,90)

# m.show_student_by_id(2)

m.remove_student(1)

m.show_students()
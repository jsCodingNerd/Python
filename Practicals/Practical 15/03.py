class Teacher:
    def __init__(self,name, subject):
        self.name = name
        self.subject = subject

    def display_teacher_info(self):
        print(f"Teacher Name : {self.name}")
        print(f"Teachers Subect : {self.subject}")

class Sports :
    def __init__(self,sname):
        self.sname = sname
    def display_sport_info(self):
        print(f"Name of sport : {self.sname}")

class Student(Teacher,Sports):
    def __init__(self, name, subject, sname, student_name, roll_no):
        Teacher.__init__(self,name, subject)
        Sports.__init__(self,sname)
        self.student_name = student_name
        self.roll_no = roll_no

    def display_student_info(self):
        print(f"Student Name : {self.student_name}")
        print(f"Stident Roll No : {self.roll_no}")
        self.display_teacher_info()
        self.display_sport_info()

s1 = Student("Mrs. Smith", "Mathematics", "Basketball", "Alice Johnson", "S12345")
s1.display_student_info()

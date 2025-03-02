class Student:
    def student_info(self,name,roll_no):
        self.name = name
        self.roll_no = roll_no

    def disp_student_info(self):
        print(f"The name of student is {self.name} and roll number is {self.roll_no}")
        
s1 = Student()
s1.student_info("john Doe",23)
s1.disp_student_info()
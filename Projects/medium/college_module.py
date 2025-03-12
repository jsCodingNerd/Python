def get_college_name():
    return input("Enter your college name :")
def display_college_name(college_name):
    print("The name of your college is ",college_name)

if __name__ == "__main__":
    college_name = get_college_name()
    display_college_name(college_name)
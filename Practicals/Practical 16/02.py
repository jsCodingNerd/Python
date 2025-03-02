#Write a Python program to create user defined exception that will check whether 
#the password is correct or not?
class InvalidPasswordError(Exception):
    def __init__(self,message="Password is incorrect."):
        self.message = message
        super().__init__(self.message)
            
def check_password(actual_password,entered_password):
    try:
        if actual_password != entered_password:
            raise InvalidPasswordError("Entered Password does not match actual Password.")
        print("Password is correct!")
    except InvalidPasswordError as e:
        print(e)

actual_password = 123
entered_password = 123

check_password(actual_password,entered_password)

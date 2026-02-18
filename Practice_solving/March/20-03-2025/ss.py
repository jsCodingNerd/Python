class PasswordError(Exception):
    def __init__(self, message = "Password is incorrect"):
        self.message = message
        super().__init__(self.message)
def check_password(password):
    correct_password = "securepassword123"
    if password != correct_password:
        raise PasswordError
try:
    user_password = input("Enter your password: ")
    check_password(user_password)
    print("Password is correct.")
except PasswordError as e:
    print(e)
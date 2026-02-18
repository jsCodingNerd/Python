class PasswordError(Exception):
    def __init__(self, message):
        self.message = message
        super().__init__(self.message)

def check_password(password):
    if len(password) < 8:
        raise PasswordError("Password must be at least 8 characters long.")
    if not any(char.isdigit() for char in password):
        raise PasswordError("Password must contain at least one digit.")
    if not any(char.isupper() for char in password):
        raise PasswordError("Password must contain at least one uppercase letter.")
    if not any(char.islower() for char in password):
        raise PasswordError("Password must contain at least one lowercase letter.")
    if not any(char in "!@#$%^&*()-_+=" for char in password):
        raise PasswordError("Password must contain at least one special character.")
    return True

try:
    user_password = input("Enter your password: ")
    if check_password(user_password):
        print("Password is valid.")
except PasswordError as e:
    print(f"Password error: {e}")
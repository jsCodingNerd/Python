class PasswordTooShortError(Exception):
    pass

class PasswordTooLongError(Exception):
    pass

class PasswordMissingCharacterError(Exception):
    pass

def check_password(password):
    if len(password) < 8:
        raise PasswordTooShortError("Password is too short. It must be at least 8 characters long.")
    if len(password) > 16:
        raise PasswordTooLongError("Password is too long. It must be no more than 16 characters long.")
    if not any(char.isdigit() for char in password):
        raise PasswordMissingCharacterError("Password must contain at least one digit.")
    if not any(char.isupper() for char in password):
        raise PasswordMissingCharacterError("Password must contain at least one uppercase letter.")
    if not any(char.islower() for char in password):
        raise PasswordMissingCharacterError("Password must contain at least one lowercase letter.")
    if not any(char in "!@#$%^&*()-_+=" for char in password):
        raise PasswordMissingCharacterError("Password must contain at least one special character (!@#$%^&*()-_+=).")

    return True

# Example usage
try:
    password = input("Enter your password: ")
    if check_password(password):
        print("Password is valid.")
except (PasswordTooShortError, PasswordTooLongError, PasswordMissingCharacterError) as e:
    print(e)
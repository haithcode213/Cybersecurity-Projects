def check_password(password):
    score = 0
    error = []

    if len(password) >= 12:
        score += 1
    else:
        error.append("Password is too short")

    if any(char.isupper() for char in password):
        score += 1
    else:
        error.append("Add uppercase letter")

    if any(char.islower() for char in password):
        score += 1
    else:
        error.append("Add lowercase letter")

    if any(char.isdigit() for char in password):
        score += 1
    else:
        error.append("Add at least one number")

    special_chars = "!@#$%^&*()-_=+[]{};:'\",.<>/?\\|"
    if any(char in special_chars for char in password):
        score += 1
    else:
        error.append("Add at least one special character")

    if score <= 2:
        print("Password strength: weak")
    elif score <= 4:
        print("Password strength: medium")
    else:
        print("Password strength: strong")

    return score, error

# Call the function after it's defined
password = input("Enter password: ")
score, error = check_password(password)

print("Score:", score)
for msg in error:
    print("-", msg)


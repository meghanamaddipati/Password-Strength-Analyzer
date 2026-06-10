import re

def check_password_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1

    if re.search("[A-Z]", password):
        score += 1

    if re.search("[a-z]", password):
        score += 1

    if re.search("[0-9]", password):
        score += 1

    if re.search("[!@#$%^&*()_+=<>?/]", password):
        score += 1

    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    else:
        return "Strong"

password = input("Enter Password: ")
strength = check_password_strength(password)

print("Password Strength:", strength)

if strength != "Strong":
    print("Suggestion: Add uppercase letters, numbers, and special characters.")
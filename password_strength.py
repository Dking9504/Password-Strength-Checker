"""
Password Strength Checker
-------------------------
A Python tool to assess the strength of a password based on:
- Length of at least 8 characters
- Presence of uppercase letters
- Presence of lowercase letters
- Presence of numbers
- Presence of special characters

Usage:
Run the script and enter a password to get a strength rating (Weak, Medium, Strong)
along with the criteria met.

No external dependencies.
"""

import re

def check_length(password):
    return len(password) >= 8

def has_uppercase(password):
    return bool(re.search(r'[A-Z]', password))

def has_lowercase(password):
    return bool(re.search(r'[a-z]', password))

def has_digit(password):
    return bool(re.search(r'\d', password))

def has_special_char(password):
    return bool(re.search(r'[!@#$%^&*(),.?":{}|<>]', password))

def password_strength(password):
    criteria = {
        "Length at least 8": check_length(password),
        "Uppercase letter": has_uppercase(password),
        "Lowercase letter": has_lowercase(password),
        "Digit": has_digit(password),
        "Special character": has_special_char(password)
    }
    score = sum(criteria.values())

    if score == 5:
        return "Strong", criteria
    elif score >= 3:
        return "Medium", criteria
    else:
        return "Weak", criteria

if __name__ == "__main__":
    pw = input("Enter password to assess: ")
    strength, details = password_strength(pw)
    print(f"Password Strength: {strength}")
    print("Criteria met:")
    for criterion, met in details.items():
        print(f"- {criterion}: {'Yes' if met else 'No'}")

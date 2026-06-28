import pandas as pd
def common_password_checker(string):
    common_passwords = pd.read_csv("10k-most-common.txt")
    if string in common_passwords:
        return "Password is too common"
def count_uppercase(string):
    return sum(1 for char in string if char.isupper())
def count_lowercase(string):
    return sum(1 for char in string if char.islower())
def count_digits(string):
    return sum(1 for char in string if char.isdigit())
def count_special_characters(string):
    return sum(1 for char in string if not char.isalnum())


def password_checker(string):
    if common_password_checker(string):
        return "Password is too common"
    if len(string) < 8:
        return "Password is too short minimum length is 8 characters"
    if count_uppercase(string) < 2:
        return "Password must contain at least 2 uppercase letters"
    if count_lowercase(string) < 2:
        return "Password must contain at least 2 lowercase letters"
    if count_digits(string) < 2:
        return "Password must contain at least 2 digits"
    if count_special_characters(string) < 2:
        return "Password must contain at least 2 special characters"
    return "Password is valid"
password = input("Enter your password: ")
print(password_checker(password))
# =============================================
#Password Strength Analyzer
#Author: Giorgos Kefalakis
#Description: Analyzes password strength based
# on length, character variety and common usage.
#=============================================



def check_length(password, score, feedback):
    length=len(password)
    if length < 8:
        feedback.append("Password is too short. Aim for at least 8 characters.")
    elif length<12:
        score +=10
        feedback.append("Consider using a longer password for better security.")
    else:
        score +=30
        feedback.append("Great! A longer password is more secure.")
    return score 
    
def check_characters(password, score, feedback):
    has_upper= False
    has_lower= False
    has_number= False
    has_special= False

    for character in password:
        if character.isupper():
            has_upper= True
        elif character.islower():
            has_lower= True
        elif character.isdigit():
            has_number= True
        else:
            has_special= True

    if has_upper:
        score +=10
    else:
        feedback.append("Add uppercase letters")

    if has_lower:
        score +=10
    else:
        feedback.append("Add lowercase letters")

    if has_number:
        score +=20
    else:
        feedback.append("Add numbers")

    if has_special:
        score +=30
    else:
        feedback.append("Add special characters like !@#$%")

    return score

def check_common_passwords(password, score, feedback):

    with open("common_passwords.txt", "r") as file:
        common_passwwords = file.read().splitlines()

    if password.lower() in common_passwwords:
        score -=40
        feedback.append("This password is very common. Avoid it.")

    return score

def get_label(score):

    if score < 40 :
        return "Weak"
    elif score < 60 :
        return "Fair"
    elif score < 80 :
        return "Strong"
    else:
        return "Very Strong"

def print_report(score, label, feedback):
    print("\n--- Password Report ---")
    print("Score: ", score, "/100")
    print("Strength: ",label)

    if feedback:
        print("\nSyggestions to improve:")
        for tip in feedback:
            print("-", tip)
def analyze(password):
    score = 0
    feedback = []

    score = check_length(password, score, feedback)
    score = check_characters(password, score, feedback)
    score = check_common_passwords(password, score, feedback)

    label = get_label(score)
    print_report(score, label, feedback)

password = input("Enter a password to check: ")
analyze(password)


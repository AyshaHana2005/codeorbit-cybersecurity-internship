def check_password_strength(password):
    score = 0
    feedback = []

    special_characters = "!@#$%^&*()-_=+[]{};:,.<>?/"

    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters.")

    has_uppercase = False
    has_lowercase = False
    has_number = False
    has_special = False

    for char in password:
        if char.isupper():
            has_uppercase = True
        elif char.islower():
            has_lowercase = True
        elif char.isdigit():
            has_number = True
        elif char in special_characters:
            has_special = True

    if has_uppercase:
        score += 1
    else:
        feedback.append("Add at least one uppercase letter (A-Z).")

    if has_lowercase:
        score += 1
    else:
        feedback.append("Add at least one lowercase letter (a-z).")

    if has_number:
        score += 1
    else:
        feedback.append("Add at least one number (0-9).")

    if has_special:
        score += 1
    else:
        feedback.append("Add at least one special character (!, @, #, $, etc.).")

    common_passwords = [
        "abc@1234",
        "hello@123",
        "password@123",
        "welcome@123",
        "admin@123",
        "qwerty@123",
        "letmein@123"
    ]

    if password.lower() in common_passwords:
        score -= 2
        feedback.append("This password is commonly used.")
        feedback.append("Choose a more unique password.")

    if len(password) >= 3:
        for i in range(len(password) - 2):
            if password[i] == password[i + 1] == password[i + 2]:
                score -= 1
                feedback.append("Avoid using the same character 3 or more times in a row.")
                break

    if score < 0:
        score = 0

    if score <= 2:
        strength = "Very Weak"
    elif score <= 3:
        strength = "Weak"
    elif score <= 4:
        strength = "Moderate"
    elif score <= 5:
        strength = "Strong"
    else:
        strength = "Very Strong"

    return strength, score, feedback


def main():
    print("=" * 40)
    print("      PASSWORD STRENGTH CHECKER")
    print("=" * 40)

    while True:
        password = input("\nEnter a password (or type 'q' to quit): ")

        if password.lower() == "q":
            print("\nThank you for using Password Strength Checker!")
            break

        strength, score, feedback = check_password_strength(password)

        print("\n" + "-" * 40)
        print("PASSWORD ANALYSIS")
        print("-" * 40)

        print("Strength :", strength)
        print("Score    :", score)

        if feedback:
            print("\nSuggestions to improve:")

            for suggestion in feedback:
                print(" -", suggestion)
        else:
            print("\nGreat! Your password meets all the requirements.")

        print("-" * 40)


if __name__ == "__main__":
    main()

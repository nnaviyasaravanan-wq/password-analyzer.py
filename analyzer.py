
import getpass
import string
import secrets


# Function 1: Analyze password strength
def analyze_password(password):

    score = 0
    feedback = []

    # Common password detection
    common_passwords = [
        "password",
        "password123",
        "123456",
        "qwerty",
        "admin",
        "letmein",
        "welcome"
    ]

    if password.lower() in common_passwords:
        return "WEAK", ["Choose a unique and unpredictable password."]

    # Check password length
    if len(password) >= 12:
        score += 1
    else:
        feedback.append("Use at least 12 characters.")

    # Check lowercase letters
    if any(c.islower() for c in password):
        score += 1
    else:
        feedback.append("Add lowercase letters.")

    # Check uppercase letters
    if any(c.isupper() for c in password):
        score += 1
    else:
        feedback.append("Add uppercase letters.")

    # Check numbers
    if any(c.isdigit() for c in password):
        score += 1
    else:
        feedback.append("Add numbers.")

    # Check special characters
    if any(c in string.punctuation for c in password):
        score += 1
    else:
        feedback.append("Add special characters.")

    # Determine strength
    if score <= 2:
        strength = "WEAK"
    elif score <= 4:
        strength = "MEDIUM"
    else:
        strength = "STRONG"

    return strength, feedback


# Function 2: Generate a strong password
def generate_password(length=16):

    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    numbers = string.digits
    special = string.punctuation

    # Guarantee at least one character from each category
    characters = [
        secrets.choice(lowercase),
        secrets.choice(uppercase),
        secrets.choice(numbers),
        secrets.choice(special)
    ]

    all_characters = lowercase + uppercase + numbers + special

    # Fill the remaining password length
    for _ in range(length - 4):
        characters.append(secrets.choice(all_characters))

    # Shuffle the characters securely
    secrets.SystemRandom().shuffle(characters)

    return ''.join(characters)


# Main program
password = getpass.getpass("Enter your password: ")

strength, suggestions = analyze_password(password)

print("\nPassword Strength:", strength)

if suggestions:
    print("\nSuggestions:")
    for suggestion in suggestions:
        print("-", suggestion)
else:
    print("Good job! All basic checks passed.")

# Offer a generated password
print("\nWould you like a strong password suggestion?")

choice = input("Enter yes or no: ")

if choice.lower() == "yes":
    new_password = generate_password()
    print("\nSuggested strong password:", new_password)

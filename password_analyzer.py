import string
import secrets

password = input("Enter your password: ")

score = 0
suggestions = []
# Common passwords
common_passwords = {
    "password",
    "123456",
    "12345678",
    "qwerty",
    "password123",
    "admin",
    "admin123",
    "letmein",
    "welcome",
    "abc123"
}

if password.lower() in common_passwords:
    suggestions.append("This is a commonly used password. Choose a more unique password.")
    score = 0
    # Check for repeated characters
if len(set(password)) <= 3 and len(password) >= 6:
    suggestions.append("Avoid using the same characters repeatedly.")
    score = max(0, score - 2)


# Check for simple sequences
sequences = [
    "123456",
    "234567",
    "345678",
    "456789",
    "abcdef",
    "bcdefg",
    "qwerty"
]

if password.lower() in sequences:
    suggestions.append("Avoid simple sequences or keyboard patterns.")
    score = max(0, score - 2)
if len(password) >= 12:
    score += 2
elif len(password) >= 8:
    score += 1
else:
    suggestions.append("Use at least 8 characters, preferably 12 or more.")
if any(char.isupper() for char in password):
    score += 1
else:
    suggestions.append("Add at least one uppercase letter.")
if any(char.islower() for char in password):
    score += 1
else:
    suggestions.append("Add at least one lowercase letter.")
if any(char.isdigit() for char in password):
    score += 1
else:
    suggestions.append("Add at least one number.")
if any(char in string.punctuation for char in password):
    score += 1
else:
    suggestions.append("Add at least one special character.")


# Determine password strength
if score <= 2:
    strength = "WEAK"
elif score <= 4:
    strength = "MEDIUM"
else:
    strength = "STRONG"


# Generate a strong password
def generate_password(length=16):
    characters = string.ascii_letters + string.digits + string.punctuation
    return ''.join(secrets.choice(characters) for _ in range(length))


# Display result
print("\n--- Password Strength Analyzer ---")
print("Password strength:", strength)
print("Score:", score, "/ 6")

if suggestions:
    print("\nSuggestions:")
    for suggestion in suggestions:
        print("-", suggestion)

    print("\nSuggested strong password:")
    print(generate_password())

else:
    print("\nYour password meets all the basic requirements!")
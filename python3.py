import random
import string

# -------------------------------
# RANDOM PASSWORD GENERATOR
# -------------------------------

print("\n" + "=" * 50)
print("           RANDOM PASSWORD GENERATOR")
print("=" * 50)
print("Create a strong and random password easily.")
print("Use letters, numbers and special characters.\n")

while True:
    try:
        length = int(input("Enter password length: "))

        if length < 4:
            print("\nPassword length should be at least 4 characters.")
            continue

        # Characters used for password generation
        characters = string.ascii_letters + string.digits + string.punctuation

        # Generate password
        password = ''.join(random.choice(characters) for _ in range(length))

        print("\n" + "-" * 50)
        print("Generated Password:")
        print(password)
        print("-" * 50)

        # Password strength
        if length >= 12:
            strength = "STRONG"
        elif length >= 8:
            strength = "MEDIUM"
        else:
            strength = "WEAK"

        print("Password Strength :", strength)

        choice = input("\nGenerate another password? (yes/no): ").lower()

        if choice != "yes":
            break

    except ValueError:
        print("\nPlease enter a valid number.")

print("\n" + "=" * 50)
print("        Thank you for using the Password Generator")
print("=" * 50)
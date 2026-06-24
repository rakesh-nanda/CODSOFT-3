import random
import string

print("=== PASSWORD GENERATOR ===")

# Step 1: Take user input
length = int(input("Enter password length: "))

print("\nSelect password complexity:")
print("1. Only Letters")
print("2. Letters + Numbers")
print("3. Letters + Numbers + Symbols")

choice = int(input("Enter your choice (1/2/3): "))

# Step 2: Define characters based on user choice
letters = string.ascii_letters
numbers = string.digits
symbols = string.punctuation

if choice == 1:
    characters = letters
elif choice == 2:
    characters = letters + numbers
elif choice == 3:
    characters = letters + numbers + symbols
else:
    print("Invalid choice! Defaulting to Letters only.")
    characters = letters

# Step 3: Generate password
password = ""
for i in range(length):
    password += random.choice(characters)

# Step 4: Display password
print("\nGenerated Password:", password)
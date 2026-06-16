import random
import string

# Password length
length = int(input("Enter password length: "))

# Character sets
uppercase = string.ascii_uppercase
lowercase = string.ascii_lowercase
numbers = string.digits
special_chars = string.punctuation

# Ensure at least one character from each category
password = [
    random.choice(uppercase),
    random.choice(lowercase),
    random.choice(numbers),
    random.choice(special_chars)
]

# Combine all characters
all_chars = uppercase + lowercase + numbers + special_chars

# Fill remaining length
for _ in range(length - 4):
    password.append(random.choice(all_chars))

# Shuffle for randomness
random.shuffle(password)

# Convert list to string
password = "".join(password)

print("\nStrong Random Password:")
print(password)
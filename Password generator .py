
import random
import string
def generate_password(length):
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    special = string.punctuation

 # At least one from each category
    password = [
        random.choice(lowercase),
        random.choice(uppercase),
        random.choice(digits),
        random.choice(special)
    ]
# Fill remaining length
    all_characters = lowercase + uppercase + digits + special
    for _ in range(length - 4):
        password.append(random.choice(all_characters))

# Shuffle so it's not predictable
    random.shuffle(password)
    return ''.join(password)

def main():
    print("=" * 30)
    print("   PASSWORD GENERATOR")
    print("=" * 30)

    length = int(input("Enter password length (min 8): "))
    if length < 8:
        print("Minimum length is 8!")
        return

    count = int(input("How many passwords to generate? "))
    print("\nGenerated Passwords:")
    print("-" * 30)
    for i in range(1, count + 1):
        print(f"{i}. {generate_password(length)}")
    print("-" * 30)

main()
import random
import string

def password_generator(length):
    characters = string.ascii_letters + string.digits + "!@#$%"
    password = "".join(random.choice(characters) for i in range(length))
    return password

print("🔐 Password Generator")
print("=" * 25)
length = int(input("Kitne characters ka password chahiye? "))
print(f"\nAapka password: {password_generator(length)}")
print("\n✅ Password ready hai!")

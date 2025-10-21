# password_simulator.py
print("=== Password Entry Simulator ===")

password = "Apple"

attempts = 0

user_input = input("Enter your password: ")

while user_input != password and attempts <2:
    print("Incorrect password try again")
    attempts += 1
    user_input = input("Enter your password: ")

if user_input == password:
    print("access granted")
else:
    print("access denied")

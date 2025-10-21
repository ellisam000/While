# password_simulator.py
print("=== Password Entry Simulator ===")

password = "color332"
attempts = 0
user_input = input("Enter a password: ")

while user_input != password and attempts < 2:
    print("Incorrect, Try again!")
    attempts += 1
    user_input = input("Enter a password: ")



if password == correct:
    print(f"Access Granted!")
else:
    print(f"Access Denied!")
# TODO 5: After the loop ends, use an if/else statement:
#   - If the user entered the correct password, print "Access Granted ✅"
#   - Otherwise, print "Access Denied 🚫"
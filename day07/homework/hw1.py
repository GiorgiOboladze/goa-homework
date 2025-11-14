correct_password = "1234"
attempts = 0

while attempts < 3:
    user_input = input("Enter password: ")

    if user_input == correct_password:
        print("Access granted!")
        break
    else:
        attempts += 1

if attempts == 3:
    print("You have reached the maximum number of attempts")
while True:
    user_input = input("Enter a positive integer: ")
    num = int(user_input)

    print(f"You entered: {num}")

    if num < 0:
            print("Your number is below 0. Try again.")
            continue

    elif num > 0:
        print("Your number is valid.")
        break

    else:
        print("Invalid input.")
        continue


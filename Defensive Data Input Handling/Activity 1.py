while True:
    age_input = input("Please enter your age: ")
    
    try:
        age = int(age_input)
        
        if 0 <= age <= 120:
            print(f"Your age is: {age}")
            break
        else:
            print("Invalid range. Please enter a number between 0 and 120.")
            
    except ValueError:
        print("Invalid input. Please enter a whole number (e.g., 25).")
while True:
    username = input("Enter your username: ")

    sanitized_user = username.replace("<script>", "").replace("</script>", "")

    if len(sanitized_user) <3:
        print("Username must be longer than 3 characters.")
        break
    
    elif len(sanitized_user) >15:
        print("username must be shorter than 15 characters.")
        break

    user_valid = True
    if not (sanitized_user.isalnum()):
        user_valid = False
        print("Error: Use only letters, numbers, and underscores.")
        break

    if user_valid == True:
        print(f"Hi, {sanitized_user}!")
        break
    else:
        print("Invalid username.")
        break
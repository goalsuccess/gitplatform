def login():
    password = input("Enter your password: ")
    if password == "secret":
        print("Login successful!")
    else:print("Login failed. Please try again.")
    
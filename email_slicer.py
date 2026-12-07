

def slice_email():
    while True:
        email = input("Enter your email address: ").lower()
        if "@" in email and "." in email:
            if " " in email:
                print("Invalid email address, please try again.")
            else:
                username, address = email.split("@", maxsplit = 1)
                return f"Your username is '{username}' and your domain is '{address}'."
        else:
            print("Invalid email address, please try again.")

print(slice_email())

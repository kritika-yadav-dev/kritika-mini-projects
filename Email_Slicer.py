email = input("Enter the email address: ")

if "@" in email:
    parts = email.split("@")
    if len(parts) == 2:
        username = parts[0]
        domain = parts[1]

        print(f"Username: {username}, Domain: {domain}")

    else:
          print("Invalid email address")


else:
       print("Invalid email address")
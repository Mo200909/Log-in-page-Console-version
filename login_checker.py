username = input("Enter Username: ")
password = input("Enter Password: ")

banned = ["admin"]
allowed_users = []

if username not in banned:
    print(f"Access Granted. Welcome, {username}")
    allowed_users.append(username)
else:
    print("Access Denied")


if password not in banned:
    print(f"Access Granted. Welcome,Your password is {password}")
    allowed_users.append(password)
else:
    print("Access Denied")


if username in allowed_users:
    print(f"Access Granted. Welcome, {username}")
else:
    print("Access Denied")

if username in allowed_users and password in allowed_users:
    print(f"Access Granted. Welcome, {username}")
else:
    print("Access Denied")



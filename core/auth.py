#core/auth.py

from getpass import getpass
from utility.data_utility import save_data

def register(data, username, email, password):
    if email in data:
        print("> User already exists")
        return

    data[email] = {
        "Username": username,
        "Password": password,
        "credentials": {}
    }

    save_data(data)

    print("> Ok")
    print("> Register successful")


def login(data, email, password):
    user = data.get(email)

    if user and user.get("Password") == password:
        return email

    print("> Invalid email or password")
    return None

def update_user_account(data, user_email, new_username=None, new_email=None, new_password=None, confirm_password=None):

    user = data.get(user_email)
    if not user:
        print("> User not found")
        return

    # nothing entered
    if not any([new_username, new_email, new_password]):
        print("> Nothing to update")
        return

    # username
    if new_username:
        user["Username"] = new_username

    # email (important: key change)
    if new_email:
        if new_email in data:
            print("> Email already exists")
            return
        data[new_email] = data.pop(user_email)
        user_email = new_email

    # password
    if new_password:
        if new_password != confirm_password:
            print("> Passwords don't match")
            return
        user["Password"] = new_password

    print("> Account updated successfully")
    return user_email
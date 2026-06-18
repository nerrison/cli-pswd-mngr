#core/manager.py

from getpass import getpass
from utility.id import generate_id

#CREATE

#add a new credential
def add_credential(user, data, platform, acc_username, acc_password):
    
    if user not in data:
        print("> Error: User not found")
        return
    
    creds = data[user].setdefault("credentials", {})
    platform_data = creds.setdefault(platform, {})

    # check duplicate username
    for acc in platform_data.values():
        if acc["username"].lower() == acc_username.lower():
            print("> Account already exists under this platform")
            return

    new_id = generate_id()

    platform_data[new_id] = {
        "username": acc_username,
        "password": acc_password
    }

    print("> Ok")
    print("> Saved successfully")
    return data

#GET

#retruns one specific credential under a platform
def get_account(user, data, platform, account):
    
    if user not in data:
        print("> Error: User not found")
        return
    
    creds = data[user].get("credentials", {})

    if platform not in creds:
        print("> Error: Platform not found")
        return

    for acc in creds[platform].values():
        if acc["username"].lower() == account.lower():
            return acc

    print("> Error: Account not found")
    return


def list_accounts(user, data, platform):
    
    if user not in data:
        print("> Error: User not found")
        return
    
    creds = data[user].get("credentials", {})

    if platform not in creds:
        print("> Error: Platform not found")
        return

    return [acc["username"] for acc in creds[platform].values()]


def list_platforms(user, data):
    if not user:
        return

    return list(data[user].get("credentials", {}).keys())


# UPDATE

def edit_credential(user, data, platform, account, new_username=None, new_password=None, confirm_password=None):

    if user not in data:
        print("> Error: User not found")
        return

    creds = data[user].get("credentials", {})

    if platform not in creds:
        print("> Error: Platform not found")
        return

    if not any([new_username, new_password]):
        print("> Nothing to update")
        return

    for acc in creds[platform].values():
        if acc["username"].lower() == account.lower():

            if new_username:
                for other in creds[platform].values():
                    if other["username"].lower() == new_username.lower() and new_username != account:
                        print("> Error: Username already exists")
                        return
                acc["username"] = new_username

            if new_password:
                if new_password != confirm_password:
                    print("> Passwords don't match")
                    return
                acc["password"] = new_password

            print("> Credential updated successfully")
            return data

    print("> Error: Account not found")


# DELETE

def delete_credential(user, data, platform, account):
    
    if user not in data:
        print("> Error: User not found")
        return
    
    creds = data[user].get("credentials", {})

    if platform not in creds:
        print("> Error: Platform not found")
        return

    for acc_id, acc in list(creds[platform].items()):
        if acc["username"].lower() == account.lower():
            del creds[platform][acc_id]
            print("> Account deleted")
            return data

    print("> Error: Account not found")

def delete_platform(user, data, platform):
    if user not in data:
        print("> Error: User not found")
        return

    creds = data[user].get("credentials", {})

    if platform not in creds:
        print("> Error: Platform not found")
        return

    del creds[platform]

    print("> Platform deleted")
    return data


# SEARCH

def search_credential(user, data, query):

    if user not in data:
        print("> Error: User not found")
        return
    
    creds = data[user].get("credentials", {})
    query = query.lower().strip()

    results = []

    for platform, accounts in creds.items():
        if query in platform.lower():
            results.append((platform, None))

        for acc in accounts.values():
            if query in acc["username"].lower():
                results.append((platform, acc["username"]))

    return results 
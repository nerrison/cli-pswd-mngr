#cli.py
from getpass import getpass
min_len = 4

def auth_menu(data):
    options = [
        "Login", 
        "Register", 
        "Exit"
    ]
    actions = [
        lambda:login_cli(data), 
        lambda:register_cli(data), 
        lambda:exit_cli()
    ]

    for i, option in enumerate(options, start=1):
        print(f"{i}. {option}")

    choice = input("> Choose: ")

    if choice.isdigit():
        index = int(choice) - 1
        if 0 <= index < len(actions):
            return actions[index]()
        else:
            print("> Error: invalid Choice")
    else:
        print("> Error")

def login_cli(data):

    email = input("> Email: ").lower().strip()
    if '@' not in email or '.' not in email:
        print("> Invalid Email")
        return
    
    password = getpass("> Password: ")
    if len(password) < min_len:
        print("> Password must be at least 4 characters")
        return
    
    from core.auth import login

    user = login(data, email, password)

    print(user)
    return user

def register_cli(data):

    username = input("> Username: ").strip()

    if not username.strip():
        print("> Username cannot be empty")
        return
    
    email = input("> Email: ").lower().strip()

    if '@' in email and '.' in email:
        password = getpass("> Password: ")

        if len(password) < min_len:
            print("Password must be at least 4 characters long")
            return

        confirm_password = getpass("> Confirm password: ") 

        if password != confirm_password:
            print("> Password does not match")
            return

        from core.auth import register
        register(data, username, email, password)

    return None

def exit_cli():
    exit()
    return None



#---- APP -----#
def manager_menu(user, data):

    options = [
        "Search",
        "Add Credential", 
        "Get Account", 
        "List Accounts",
        "List Platforms",
        "Rename Account",
        "Delete Credential",
        "Delete Platform",
        "Update Credential",
        "Logout"
        ]
    
    actions = [
        lambda:search_cli(user,data),
        lambda:add_credential_cli(user, data),
        lambda:get_account(user,data),
        lambda:list_accounts(user,data),
        lambda:list_platform(user,data),
        lambda:edit_credential_cli(user,data),
        lambda:delete_account(user,data),
        lambda:delete_platform(user,data),
        lambda:update_user_cli(user,data),
        lambda:logout_cli(user,data)
        ]
    
    for i, option in enumerate(options, start=1):
        print(f"{i}. {option}")

    choice = input("> Choose: ")

    if choice.isdigit():
        index = int(choice) - 1
        if 0 <= index < len(actions):
            return actions[index]()

def search_cli(user, data):
    print("\n Search")

    query = input("> Search: ")

    from core.manager import search_credential
    results = search_credential(user, data, query)

    if not results:
        print("> No results found")
        return

    for platform, username in results:
        if username:
            print(f"> {platform} -> {username}")
        else:
            print(f"> {platform}")

def add_credential_cli(user, data):
        
        print("\n Add Account")

        platform = input("> Platform: ").lower().strip()
        acc_username = input("> Account username: ").strip()
        acc_password = getpass("> Account Password: ")

        from core.manager import add_credential
        return add_credential(user,data, platform, acc_username, acc_password)

def get_account(user, data):
    print("\n  Get account")

    platform = input("> Platform: ").lower().strip()
    account = input("> Account: ").strip()

    from core.manager import get_account
    acc = get_account(user, data, platform, account)

    if acc:
        print(f"> Username: {acc['username']}")
        print(f"> Password: {acc['password']}")

def list_accounts(user, data):
    print("\n list Accounts under Platform")

    platform = input("> Platform: ").lower().strip()

    from core.manager import list_accounts
    accounts = list_accounts(user, data, platform)

    if accounts:
        for acc in accounts:
            print(f"> {acc}")

def list_platform(user, data):
    print("\n List Platforms")

    from core.manager import list_platforms
    platforms = list_platforms(user, data)

    if platforms:
        for p in platforms:
            print(f"> {p}")

def edit_credential_cli(user, data):
    print("\n Edit Credential (press Enter to skip fields)")

    platform = input("> Platform: ").lower().strip()
    account = input("> Current Username: ").strip()

    new_username = input("> New Username: ").strip()

    new_password = getpass("> New Password: ")
    confirm_password = None

    if new_password:
        confirm_password = getpass("> Confirm Password: ")

    from core.manager import edit_credential

    return edit_credential(
        user,
        data,
        platform,
        account,
        new_username if new_username else None,
        new_password if new_password else None,
        confirm_password
    )

def delete_account(user,data):

    print("\n Delete account")

    platform = input("> Platform: ").lower().strip()
    account = input("> Account: ").strip()

    from core.manager import delete_credential
    return delete_credential(user, data, platform, account)

def delete_platform(user,data):

    print("\n Delete Platform")
    platform = input("> Platform: ").lower().strip()

    from core.manager import delete_platform
    return delete_platform(user, data, platform)

def update_user_cli(user, data):
    print("\n Update Main Account (press Enter to skip any field)")

    new_email = input("> New Email: ").strip().lower()
    new_username = input("> New Username: ").strip()

    new_password = getpass("> New Password: ")
    confirm_password = None

    if new_password:
        confirm_password = getpass("> Confirm Password: ")

    from core.auth import update_user_account

    result = update_user_account(
        data,
        user,
        new_username if new_username else None,
        new_email if new_email else None,
        new_password if new_password else None,
        confirm_password
    )

    return result if result else user

def logout_cli(user, data):
    print("\n Logging Out")
    return "LOGOUT"


#main.py

from utility.data_utility import load_data, save_data
from cli import auth_menu, manager_menu

def main():
    data = load_data()

    while True:
        user = None

        # AUTH LOOP
        while not user:
            user = auth_menu(data)

        print("> Ok")
        print("> Login successful\n")
        print(f"Welcome {data[user]['Username']} !")

        # MANAGER LOOP
        while user:
            result = manager_menu(user, data)

            if result is "LOGOUT":
                user = None
            elif isinstance(result, str):
                print(result)

            save_data(data)

main()
    


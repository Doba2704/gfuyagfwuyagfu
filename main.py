# def deposit():
#     amount = int(input("amount:"))
#     if amount >= 0:
#         print(f"+ ${amount}")
#     else:
#         raise ValueError("amount cannot be negative.")
#
# try:
#     deposit()
# except ValueError as ve:
#     print(ve)
a = input("a: ")

# try:
#     print(a/5)
# except TypeError as te:
#     print(te)
#     try:
#         a = int(a)
#         print(a/5)
#     except ValueError as ve:
#         print(ve)
import colorama

dict = {
    "user1": "10-12",
    "user2": "11-12",
    "user3": "13-14",
    "user4": "15-16"
}

while True:
    user = input("user_name: ")
    try:
        print(dict[user])
    except KeyError as ke:
        print(colorama.Fore.RED + f'User {ke} not found.' + colorama.Style.RESET_ALL)
        try:
            colorama.Style.random()
        except AttributeError as ae:
            print(ae)
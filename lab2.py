# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.
    # Лабораторна робота №2
    # Консольна міні-програма «Електронний щоденник»
    # Автор: Прізвище Ім'я   (впиши свої дані)

    # Імітована база даних: логін -> дані користувача.
    # Оцінки — це список (за 12-бальною шкалою).


users = {
    "ivan":   {"password": "1234",     "name": "Іван Петренко",    "grades": [10, 8, 12, 5, 9, 11, 7]},
    "olena":  {"password": "qwerty",   "name": "Олена Коваленко",  "grades": [12, 12, 11, 10, 9, 12]},
    "maksym": {"password": "pass2024", "name": "Максим Шевченко",  "grades": [3, 5, 2, 7, 4, 6, 1, 8]},
}

MAX_ATTEMPTS = 3


def show_grades(user):
    grades = user["grades"]
    good = sum(1 for g in grades if g >= 5)
    print(f"\nВітаємо, {user['name']}!")
    print("Ваші оцінки:", *grades)
    print(f"Усього: {len(grades)} | Задовільних (5-12): {good} | Незадовільних (1-4): {len(grades) - good}")


def login():
    for attempt in range(1, MAX_ATTEMPTS + 1):
        username = input("Логін: ").strip()
        password = input("Пароль: ").strip()
        if username in users and users[username]["password"] == password:
            return users[username]
        print(f"Невірний логін або пароль! Залишилось спроб: {MAX_ATTEMPTS - attempt}\n")
    print("Спроби закінчилися. Доступ заборонено.")
    return None


print("=== ЕЛЕКТРОННИЙ ЩОДЕННИК ===")
while True:
    user = login()
    if user:
        show_grades(user)
    if input("\nУвійти ще раз? (так/ні): ").strip().lower() != "так":
        print("До побачення!")
        break

# See PyCharm help at https://www.jetbrains.com/help/pycharm/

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
    "ivan": {
        "password": "1234",
        "name": "Іван Петренко",
        "grades": [10, 8, 12, 5, 9, 11, 7],
    },
    "olena": {
        "password": "qwerty",
        "name": "Олена Коваленко",
        "grades": [12, 12, 11, 10, 9, 12],
    },
    "maksym": {
        "password": "pass2024",
        "name": "Максим Шевченко",
        "grades": [3, 5, 2, 7, 4, 6, 1, 8],
    },
    "sofia": {
        "password": "sofia_77",
        "name": "Софія Бондаренко",
        "grades": [6, 7, 5, 8, 4, 9],
    },
    "andrii": {
        "password": "admin",
        "name": "Андрій Мельник",
        "grades": [2, 3, 4, 1, 3],
    },
}

MAX_ATTEMPTS = 3


def show_grades(user):
    """Виводить усі оцінки користувача та статистику."""
    grades = user["grades"]

    # Підрахунок оцінок
    satisfactory = 0  # від 5 до 12
    unsatisfactory = 0  # від 1 до 4
    for grade in grades:
        if 5 <= grade <= 12:
            satisfactory += 1
        elif 1 <= grade <= 4:
            unsatisfactory += 1

    print("\n" + "=" * 40)
    print(f"Вітаємо, {user['name']}!")
    print("=" * 40)
    print("Ваші оцінки:", end=" ")
    for grade in grades:
        print(grade, end=" ")
    print()
    print(f"Усього оцінок: {len(grades)}")
    print(f"Задовільних (5-12): {satisfactory}")
    print(f"Незадовільних (1-4): {unsatisfactory}")
    print("=" * 40)


def login():
    """Запитує логін і пароль. Повертає дані користувача або None."""
    for attempt in range(1, MAX_ATTEMPTS + 1):
        username = input("Логін: ").strip()
        password = input("Пароль: ").strip()

        if username in users and users[username]["password"] == password:
            return users[username]

        left = MAX_ATTEMPTS - attempt
        if left > 0:
            print(f"Невірний логін або пароль! Залишилось спроб: {left}\n")
        else:
            print("Спроби закінчилися. Доступ заборонено.")
    return None


print("=== ЕЛЕКТРОННИЙ ЩОДЕННИК ===")

while True:
    user = login()
    if user is not None:
        show_grades(user)

    again = input("\nУвійти ще раз? (так/ні): ").strip().lower()
    if again != "так":
        print("До побачення!")
        break
    print()

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print_hi('PyCharm')

# See PyCharm help at https://www.jetbrains.com/help/pycharm/

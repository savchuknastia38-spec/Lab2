# Лабораторна робота №2: «Електронний щоденник»
# Автор: Савчук Анастасія

users = {  # логін: (пароль, ім'я, оцінки за 12-бальною шкалою)
    "ivan": ("1234", "Іван Петренко", [10, 8, 12, 5, 9, 11, 7]),
    "olena": ("qwerty", "Олена Коваленко", [12, 12, 11, 10, 9, 12]),
    "maksym": ("pass2024", "Максим Шевченко", [3, 5, 2, 7, 4, 6, 1, 8]),
}


def login():
    for left in (2, 1, 0):
        user = users.get(input("Логін: ").strip())
        password = input("Пароль: ").strip()
        if user and user[0] == password:
            return user
        print(f"Невірний логін або пароль! Залишилось спроб: {left}")
    print("Спроби закінчилися. Доступ заборонено.")


print("=== ЕЛЕКТРОННИЙ ЩОДЕННИК ===")
while True:
    if user := login():
        _, name, grades = user
        good = sum(g >= 5 for g in grades)
        print(f"\nВітаємо, {name}!")
        print("Ваші оцінки:", *grades)
        print(f"Усього: {len(grades)} | Задовільних (5-12): {good} | Незадовільних (1-4): {len(grades) - good}")
    if input("\nУвійти ще раз? (так/ні): ").strip().lower() != "так":
        print("До побачення!")
        break

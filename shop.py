import sqlite3  
# импортируем модуль для работы с SQLite

# подключаемся к базе (если нет — создастся файл store.db)
conn = sqlite3.connect('store.db')
cursor = conn.cursor()  # создаём курсор для выполнения запросов

# уникальный ID, создаётся автоматически
# название товара
# категория товара
# цена товара

# создаём таблицу товаров, если ещё нет
cursor.execute('''
CREATE TABLE IF NOT EXISTS clothes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,                    
    category TEXT NOT NULL,               
    price REAL NOT NULL                    
)
''')

conn.commit()  # сохраняем изменения в базе

# функция для добавления нового товара
def add_item():
    name = input("Название товара: ")  # вводим название
    category = input("Категория: ")    # вводим категорию
    price = float(input("Цена: "))     # вводим цену и преобразуем в число
    cursor.execute("INSERT INTO clothes (name, category, price) VALUES (?, ?, ?)", (name, category, price))  # добавляем в таблицу
    conn.commit()  # сохраняем изменения
    print("✅ Товар добавлен!")

# функция для показа всех товаров
def show_items():
    cursor.execute("SELECT * FROM clothes")  # выбираем все записи
    items = cursor.fetchall()  # получаем список всех товаров
    if items:  # если есть товары
        for item in items:  # перебираем каждый товар
            print(f"{item[0]}. {item[1]} — {item[2]} — {item[3]} сом")  # выводим ID, название, категорию, цену
    else:
        print("📭 Товаров пока нет.")

# функция для изменения цены товара
def update_price():
    item_id = int(input("Введите ID товара: "))  # вводим ID
    new_price = float(input("Новая цена: "))     # вводим новую цену
    cursor.execute("UPDATE clothes SET price = ? WHERE id = ?", (new_price, item_id))  # обновляем цену
    conn.commit()  # сохраняем
    print("✅ Цена обновлена!")

# функция для удаления товара
def delete_item():
    item_id = int(input("Введите ID товара для удаления: "))  # вводим ID
    cursor.execute("DELETE FROM clothes WHERE id = ?", (item_id,))  # удаляем запись
    conn.commit()  # сохраняем
    print("🗑️ Товар удалён!")

# главное меню программы
while True:
    print("""
🛍️  Магазин одежды
1 — Показать все товары
2 — Добавить товар
3 — Изменить цену
4 — Удалить товар
0 — Выйти
""")
    choice = input("Выберите действие: ")  # выбираем действие

    if choice == '1':
        show_items()  # показать все товары
    elif choice == '2':
        add_item()  # добавить товар
    elif choice == '3':
        update_price()  # изменить цену
    elif choice == '4':
        delete_item()  # удалить товар
    elif choice == '0':
        print("👋 Выход из магазина.")
        break  # выход из программы
    else:
        print("❌ Неверный ввод. Попробуйте снова.")

conn.close()  # закрываем соединение с базой после выхода

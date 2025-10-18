# '''База данных (БД) — это место, 
# где хранятся данные так, чтобы их было удобно искать,
# изменять и использовать.

# Примеры из жизни:

# Телефонная книга → имена и номера

# Школьный журнал → имена учеников, оценки

# Интернет-магазин → список товаров, цены, наличие

# 💡 Главное: база данных структурирована, 
# то есть информация хранится в таблицах, и её легко обрабатывать.

# 2️⃣ Основные элементы БД

# Таблица (Table) – как лист в Excel, где данные хранятся по 
# строчкам и столбцам.

# Строка (Row) – отдельная запись (например, один ученик).

# Столбец (Column) – тип информации (например, имя, возраст, оценка).

# Запись (Record) – одна строчка таблицы.

# Поле (Field) – один столбец таблицы.

# '''



# # Список учеников (имитация таблицы)
# students = [
#     {"name": "Аня", "age": 10, "class": "4А"},
#     {"name": "Катя", "age": 11, "class": "5Б"},
#     {"name": "Маша", "age": 10, "class": "4А"}
# ]

# # Выводим всех учеников
# for student in students:
#     print(student["name"], "-", student["class"])



# students.append({"name": "Оля", "age": 11, "class": "5А"})


# # for student in students:
# #     if student["name"] == "Маша":
# #         print(student)


# # for student in students:
# #     if student["name"] == "Катя":
# #         student["class"] = "6Б"


# # students = [s for s in students if s["name"] != "Аня"]



# '''CREATE TABLE students(
#   id INTEGER PRIMARY KEY,
#   name TEXT NOT NULL,
#   age INTEGER,
#   email TEXT
# );'''


# import sqlite3 #импортируем базу sqlite3

# conn = sqlite3.connect('school.db')

# '''
# Создаём соединение с базой данных:

# Если файла school.db нет — он создастся.

# Если есть — Python подключится к нему.
# conn = connection (соединение).'''

# cursor = conn.cursor()

# '''Создаём «курсор» — объект, через который мы
# # # отправляем SQL-запросы (типа CREATE, INSERT, SELECT) в базу.'''

# # # cursor.execute("""
# # #                CREATE TABLE IF NOT EXISTS students(
# # #                    id INTEGER PRIMARY KEY,
# # #                    name TEXT NOT NULL,
# # #                    age INTEGER,
# # #                    email TEXT
# # #                    )
# # #                    """)


# # # '''
# # # Выполняем SQL-запрос, который создаёт таблицу students:

# # # id INTEGER PRIMARY KEY → колонка id, уникальная (нельзя два одинаковых).

# # # name TEXT NOT NULL → колонка для имени, NOT NULL значит — обязательно должно быть значение.

# # # age INTEGER → возраст, можно хранить числа.

# # # email TEXT → колонка для почты, текст.

# # # IF NOT EXISTS → создаст таблицу только если её ещё нет.
# # # '''

# # # conn.commit()

# # # '''Сохраняем все изменения в базе. Без этого они могут пропасть 
# # # (SQLite держит их в памяти, пока не сделать commit)'''

# # # # conn.close()

# # # '''Закрываем соединение с базой, чтобы освободить ресурсы.'''

# # # cursor.execute("INSERT INTO students (name, age, email) VALUES (?, ?, ?)", ("Азамат", 14, "a@ex.com"))

# # # conn.commit()

# # # # print("\nВсе студенты:")
# # # # cursor.execute("SELECT * FROM students")
# # # # rows = cursor.fetchall()
# # # # for row in rows:
# # # #     print(row)


# # # cursor.execute("UPDATE students SET age = 17 WHERE name = 'Азамат'")
# # # conn.commit()

# # # print("\nПосле обновления возраста у Медины:")
# # # cursor.execute("SELECT * FROM students")
# # # rows = cursor.fetchall()
# # # for row in rows:
# # #     print(row)
    
    
    
    
# # # cursor.execute("DELETE FROM students WHERE name = 'Азамат'")
# # # conn.commit()


# # # print("\nПосле удаления Азамата:")
# # # cursor.execute("SELECT * FROM students")
# # # rows = cursor.fetchall()
# # # for row in rows:
# # #     print(row)

# # # conn.close()

# # import sqlite3

# # conn = sqlite3.connect('library.db')
# # cur = conn.cursor()

# # cur.execute("""
# # CREATE TABLE IF NOT EXISTS books (
# #     id INTEGER PRIMARY KEY,
# #     title TEXT,
# #     author TEXT,
# #     year INTEGER
# # )
# # """)

# # cur.execute("INSERT INTO books (title, author, year) VALUES (?, ?, ?)", 
# #             ("Война и мир", "Лев Толстой", 1869))
# # cur.execute("INSERT INTO books (title, author, year) VALUES (?, ?, ?)", 
# #             ("1984", "Джордж Оруэлл", 1949))
# # cur.execute("INSERT INTO books (title, author, year) VALUES (?, ?, ?)", 
# #             ("Учебник Python", "Иван Иванов", 2020))
# # conn.commit()


# # print("\nВсе книги:")
# # for row in cur.execute("SELECT * FROM books"):
# #     print(row)
    
    
# # cur.execute("UPDATE books SET year = ? WHERE title = ?", (1950, "1984"))
# # conn.commit()



# # cur.execute("DELETE FROM books WHERE title = ?", ("Учебник Python",))
# # conn.commit()

# # # Выводим только названия всех книг
# # print("\nТолько названия:")
# # for row in cur.execute("SELECT title FROM books"):
# #     print(row)
    
    
# # # Добавляем новое поле genre
# # cur.execute("ALTER TABLE books ADD COLUMN genre TEXT")

# # # Обновляем жанры
# # cur.execute("UPDATE books SET genre = ? WHERE title = ?", ("роман", "Война и мир"))
# # cur.execute("UPDATE books SET genre = ? WHERE title = ?", ("фантастика", "1984"))
# # conn.commit()


# '''SQL: SELECT, INSERT, DELETE, UPDATE.'''

# # Подключаем библиотеку sqlite3
# import sqlite3

# # 1. Создаем подключение к базе данных
# # Если файла students.db ещё нет, он будет создан автоматически
# conn = sqlite3.connect('students.db')

# # Создаем курсор — объект, через который выполняются SQL-запросы
# cursor = conn.cursor()

# cursor.execute("""
# CREATE TABLE IF NOT EXISTS students (
#     id INTEGER PRIMARY KEY AUTOINCREMENT,
#     name TEXT,
#     age INTEGER
# )
# """)

# # 3. Заполняем таблицу начальными данными
# cursor.execute("INSERT INTO students (name, age) VALUES ('Aigerim', 16)")
# cursor.execute("INSERT INTO students (name, age) VALUES ('Malika', 17)")
# cursor.execute("INSERT INTO students (name, age) VALUES ('Medina', 18)")

# print("=== SELECT: Все студенты ===")
# cursor.execute("SELECT * FROM students")
# rows = cursor.fetchall() # получаем все строки
# for row in rows:
#     print(row)
    
    
# print("=== SELECT: Только имена: ===")
# cursor.execute("SELECT name FROM students")
# for row in cursor.fetchall():
#     print(row)
    
# # 5. INSERT — добавление новых данных 
# cursor.execute("INSERT INTO students (name, age) VALUES ('Alina', 16)")
# cursor.execute("INSERT INTO students (name, age) VALUES ('Nursultan', 11)")
# conn.commit()

# print("\n=== После INSERT ===")
# cursor.execute("SELECT * FROM students")
# for row in cursor.fetchall():
#     print(row)
    
# # 6. UPDATE — изменение данных
# cursor.execute("UPDATE students SET age = 16 WHERE name = 'Malika'")
# cursor.execute("UPDATE students SET name = 'Diana' WHERE name = 'Dana'")
# conn.commit()

# print("\n=== После UPDATE ===")
# cursor.execute("SELECT * FROM students")
# for row in cursor.fetchall():
#     print(row)


# # 7. DELETE — удаление данных
# cursor.execute("DELETE FROM students WHERE name = 'Kamila'")
# cursor.execute("DELETE FROM students WHERE age = 17")
# conn.commit()

# print("\n=== После DELETE ===")
# cursor.execute("SELECT * FROM students")
# for row in cursor.fetchall():
#     print(row)

# # 8. Закрываем соединение
# conn.close()


CREATE TABLE students (
    id INTEGER PRIMARY KEY,
    name TEXT,
    age INTEGER,
    class TEXT
)


INSERT INTO students (name, age, class) VALUES
('Аня', 14, 'Программирование'),
('Борис', 16, 'Математика'),
('Виктория', 17, 'Программирование'),
('Гена', 15, 'Физика'),
('Диана', 16, 'Математика');

SELECT * FROM students WHERE age > 15;

SELECT * FROM students WHERE name LIKE 'Ви%';

SELECT * FROM students WHERE class = 'Математика' AND age > 15;

SELECT * FROM students WHERE age < 15 OR class = 'Физика';
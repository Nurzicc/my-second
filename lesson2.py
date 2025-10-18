# '''Методы строк и методы списков'''

# text = '   Привет, Аслан   '

# # print(text.lower())
# # print(text.upper())
# # print(text.strip())
# # print(text.replace())
# # print(text.split()) #разделяет элементы через запятую

# # import random

# # print('Привет, давай сыграем в игру угадай число! ')

# # secret = random.randint(1, 5)

# # guess = int(input('Я загадал число от 1 до 10. Угадай его: '))

# # while guess != secret:
# #     print('Неправльно!')
# #     guess = int(input('Попробуй снова: '))
    
# # print ('Маладец, ты угадал!')

# '''Функиции и лямбда функции(анонимные функции)'''

# # def calculate_salary(day_rate, days_worked):
# #     return day_rate * days_worked

# # print(calculate_salary(1000, 22))


# # def can_drive(age):
# #     if age >= 18:
# #         return 'Можно получить права'
# #     return 'Еще рано!'

# # print(can_drive(14))

# '''Принимает список словарей, где каждый словарь содержит имя ученика и его балл ("name" и "score").

# Проверяет, у кого из учеников балл больше 80.

# Возвращает список имён тех учеников, у кого балл выше 80.'''

# def filter_good_movies(movies):    # функция принимает список фильмов (каждый — словарь с названием и рейтингом)
#     good = []                      # создаём пустой список для хороших фильмов
#     for movie in movies:           # проходим по каждому фильму
#         if movie["rating"] >= 7:   # если рейтинг фильма 7 или больше
#             good.append(movie["title"])  # добавляем его название в список
#     return good                    # возвращаем список хороших фильмов

# films = [  # список фильмов
#     {"title": "Inception", "rating": 8.8},
#     {"title": "Morbius", "rating": 4.5},
#     {"title": "Interstellar", "rating": 8.6},
# ]

# print(filter_good_movies(films))  
# # вызываем функцию с этим списком — выведет ['Inception', 'Interstellar']


# reverse = lambda text: text[:: -1]
# print(reverse('Daniel'))

# names = ['Daniel', 'Aslan', 'Ignat', 'Omar']

# long_names = list(filter(lambda name: len(name) > 4, names))

# print(long_names)


# #Выведите функцию которая рассчитывает индекс тела, чтобы принимала вес и рост, возвращает вес и рост в квадрате

# # вес * рост2


# def bmi(weight, height):
#     return weight / (height**2)

# print(bmi(65, 156))




# def top_students(students):        # функция принимает список словарей с именами и баллами
#     result = []                    # создаём пустой список для имён лучших
#     for student in students:       # проходим по каждому ученику
#         if student["score"] > 80:  # если его балл больше 80
#             result.append(student["name"])  # добавляем его имя в результат
#     return result                  # возвращаем список лучших имён

# students = [  # список учеников
#     {"name": "Али", "score": 75},
#     {"name": "Бека", "score": 91},
#     {"name": "Айдана", "score": 87}
# ]

# print(top_students(students))  # выведет: ['Нуразиз', 'Айдана']



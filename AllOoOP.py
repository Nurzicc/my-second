# # class Animal:
# #     def sound(self): 
# #         print("...")
        
# # class Dog(Animal):
# #     def sound(self): 
# #         print("Гав")

# # class Animal:
# #     def sound(self):
# #         print("Животное издает звук")

# # class Dog(Animal):
# #     def sound(self):
# #         print("Гав")

# # class Cat(Animal):
# #     def sound(self):
# #         print("Мяу")




# class Student:
#     def __init__(self, name, grade):
#         self.name = name
#         self.grade = grade   # оценка открытая

# s = Student("Алина", 5)
# print(s.grade)  # можно прямо менять
# s.grade = 1000  # никто не мешает сломать
# print(s.grade)  # 1000 😲



# class Student:  #защищенный объект
#     def __init__(self, name, grade):
#         self.name = name
#         self._grade = grade   # одно _ значит "не трогать напрямую"

# s = Student("Алина", 5)
# print(s._grade)  # вроде видно, но _ подсказывает: "не лезь"


# # class Student:
# #     def __init__(self, name, ):
# #         self.name = name
# #         self.__grade = 5

# #     def get_grade(self):
# #         return self.__grade

# # s = Student("Алина")
# # print(s.get_grade())   # 5


# class Student:
#     def __init__(self, name, grade):
#         self.name = name
#         self.__grade = grade

#     def get_grade(self):
#         return self.__grade

#     def set_grade(self, grade):
#         if 1 <= grade <= 5:
#             self.__grade = grade
#         else:
#             print("Оценка должна быть 1–5")

# s = Student("Алина", 5)
# # print(s.get_grade())   # 5
# # s.set_grade(4)
# print(s.get_grade())   # 4
# s.set_grade(100)       # Ошибка


# class Person:
# #     def __init__(self):
# #         self._age = 0  # приватное поле

# #     def set_age(self, value):
# #         if 0 <= value <= 120:
# #             self._age = value
# #         else:
# #             print("Возраст должен быть от 0 до 120")

# #     def get_age(self):
# #         return self._age

# # p = Person()
# # p.set_age(25)
# # print(p.get_age())  # 25

class Person:
    def __init__(self):
        self._age = 0

    @property
    def age(self):       # геттер
        return self._age

    @age.setter
    def age(self, value):  # сеттер
        if 0 <= value <= 120:
            self._age = value
        else:
            print("Возраст должен быть от 0 до 120")

p = Person()
p.age = 25        # вместо p.set_age(25)
print(p.age)      # вместо p.get_age()
p.age = -5        # Ошибка



# '''ООП - ОбЪектно ориентированное программирование'''

# class Cat:
#     pass

# class Cat:
#     def __init__(self, name):
#         self.name = name

# #экземпляр класса    
# cat1 = Cat('Мурзик')
# print(cat1.name)
      

# class Cat:
#     def __init__(self, name, color):
#         self.name = name
#         self.color = color

# cat1 = Cat('Барсик', 'серый')
# cat2 = Cat('Мия', 'рыжый')

# print(cat1.name, cat2.color)
# print(cat2.name, cat1.color)


# class Cat:
#     def __init__(self, name, color):
#         self.name = name
#         self.color = color
        
#     def say_hello(self, owner):
#         print(f'{self.name} говорит: привет, {owner}!')

# cat1 = Cat('Барсик', 'белый')
# cat1.say_hello('Даниел')


class Student:
    def __init__(self, name, age, grade):
        self.name = name 
        self.age = age 
        self.grade = grade
        
        
    def introduce(self):
        print(f'Меня зовут {self.name}, мне {self.age} я учусь {self.grade} классе' )

    
student1 = Student('Айбек', 16, 10)  
student2 = Student('Айжан', 17, 11)


student1.introduce() 
student2.introduce()



'''
✅ Задание 1: Класс `Person`

Создай класс `Person`, который при создании объекта принимает имя и возраст.
Сделай так, чтобы после создания объекта можно было получить имя и возраст через атрибуты.

**Пример:**

```python
person = Person("Алина", 15)
print(person.name)   # Алина
print(person.age)    # 15   
'''

'''Напиши функцию hello(), которая просто печатает строку "Привет, друг!"'''



''' ✅ Задание 2: Класс Rectangle

Создай класс Rectangle, который принимает длину и ширину.
Проверь, что значения сохраняются в атрибутах length и width.

Пример:

r = Rectangle(10, 5)
print(r.length)   # 10
print(r.width)    # 5
'''


''' ✅ Задание 3: Класс Student

Создай класс Student, в котором хранятся:

* имя студента
* его класс (например: "10A")
* список его любимых предметов

Пример:

s = Student("Айбек", "10A", ["Математика", "Информатика"])
print(s.name)       # Айбек
print(s.grade)      # 10A
print(s.subjects)   # ['Математика', 'Информатика']

---
'''
## ✅ Задание 4: Класс Point
'''
Создай класс Point, который хранит координаты x и y.

Пример:

p = Point(3, 7)
print(p.x)   # 3
print(p.y)   # 7

---

 ✅ Задание 5: Класс Book

Создай класс Book, который принимает название книги, имя автора и год выпуска.

Пример:

b = Book("1984", "Джордж Оруэлл", 1949)
print(b.title)   # 1984
print(b.author)  # Джордж Оруэлл
print(b.year)    # 1949

---
'''

'''Наследование'''


# Родительский класс
class Animal:
    def __init__(self, name):
        self.name = name

    def show_name(self):
        print(f'Меня зовут {self.name}')
        
class Dog(Animal):
    def bark(self):
        print('Гав-гав')

dog = Dog('Бобик')
dog.show_name()
dog.bark()

class User:
    def set_name(self, name):
        self.name = name

class Admin(User):
    def set_role(self, role):
        self.role = role

    def show_info(self):
        print(f"Имя: {self.name}, Роль: {self.role}")

a = Admin()
a.set_name("Мадина")   # от User
a.set_role("Админ")    # своё
a.show_info()


class Product:
    def set_info(self, title, price):
        self.title = title
        self.price = price
        
        
class DiscountedProduct(Product):
    def set_discount(self, percent):
        self.discount = percent
        
    def show_price(self):
        final_price = self.price - (self.price * self.discount / 100)
        print(f'{self.title}: {final_price} сомов со скидкой {self.discount}%')
        
dp = DiscountedProduct()
dp.set_info("Ручка", 100)   # из Product
dp.set_discount(20)         # своё
dp.show_price()

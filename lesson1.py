# num1 = 15 
# num2 = 50

# a = 15 # нельзя 

# Daniel = 13

'''Списки, кортежи, словари'''

# startum = ['Daniel', 'Mustagfa', 'Asylbek', 'Adelina', 'Zulhijja']
# print(startum[3])


# startum = ('Daniel', 'Mustagfa', 'Asylbek', 'Adelina', 'Zulhijja')


# startum = {'Zulhijja': 15,
#            'Daniel' : 13,}

# user = {
#     'имя': 'Adelina',
#     'возраст': 15,
#     'город': 'Osh'
# }   #ключ   #значение

# print(user['возраст'])



import random


print("Добро пожаловать в игру Камень, ножницы, бумага!")

user_choice = input('Вебери: камень, ножницы или бумага: ')

options = ['камень', 'ножницы', 'бумага']

computer_choice = random.choice(options)

print('Компьютер выбрал: ', computer_choice)

if user_choice == computer_choice:
    print('Ничья')
elif user_choice == "камень" and computer_choice == "ножницы":
    print("Ты выиграл! Камень ломает ножницы.")
elif user_choice == "ножницы" and computer_choice == "бумага":
    print("Ты выиграл! Ножницы режут бумагу.")
elif user_choice == "бумага" and computer_choice == "камень":
    print("Ты выиграл! Бумага заворачивает камень.")
    
elif user_choice == "камень" and computer_choice == "бумага":
    print("Ты проиграл! Бумага заворачивает твой камень.")
elif user_choice == "ножницы" and computer_choice == "камень":
    print("Ты проиграл! Камень ломает твои ножницы.")
elif user_choice == "бумага" and computer_choice == "ножницы":
    print("Ты проиграл! Ножницы режут твою бумагу.")
    
else:
    print('Ты ввел неправильное слово. попробуй еще раз!')




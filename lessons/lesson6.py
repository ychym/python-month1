# Функции: виды параметров(required positional,unrequired positional,args,kwargs), возвращение данных,
# виды аргументов;
#        -Функциялар: параметрлердин түрлөрү,
#        маалыматты кайтаруу, аргументтердин түрлөрү.
# def- define
# DRY-don't repeat yourself

'''из чего стоит функция?'''
from curses.ascii import isalpha

# определение название(параметры) :
#    выражение
#    возврашение результата.
#
# вызов функции
# название


# def menu(**kwargs):#dictionary turundo
#     return kwargs
# mon=menu(eat='plov',drink='tea')
# print(mon)

# def plus(*args):#tuple tuzot,kirgizuuchu argumennttin sany kop bolgondo koldonulat
#     return sum(args)
# print(plus(1,2,3,4,5,6))

# def calc_items(qty:int,item:str,price:float):
#     result=f'Price of the {item}:{qty*price:.2f}'
#     return result
#
# while True:
#     item_in = input('Enter item: ')
#     qty_in=int(input(f'Enter {item_in}\'quantity: '))
#     price_in=float(input(f"Enter {item_in}'price: "))
#     print(calc_items(qty_in,item_in,price_in))

#print(calc_items(6,'bananas',1.74))

#
# def get_square(length:int,width:int)->int:
#     """Prinimaet dlinu i shirinu,vozrashaet ploshad""" #function dokumentatsiya kyla alabyz
#     return length*width

#print(get_square(4,5))

#print(get_square.__doc__)
#print(help(get_square))#built-in chykpait sebebi ozubuz tusduk

#print(help(len))# built-in vstroennye function,developers made for us
#print(len.__doc__)

# length=12
# width=4
# square_2=length*width
# print(square_2)

# word = 'python'
# letters_count = len(word)#include return()
# print(letters_count)
# print(letters_count + 5)


# def some_name(name,surname=None):#name is required positional parameter,surname is unrequired positional parameter.surname ge arkandai maani bere alabyz ex. None
#     print(f'Name:{name}\nSurname:{surname}')
# some_name('Yrysgul','Ismanova')#required positional argument
# some_name('Kim')
# some_name('Ismanova','Yrysgul')
# some_name(surname='Ismanova',name='Yrysgul')#keyword arguments
# #some_name(input(),input())

"""
Напишите функцию, принимающую Фамилия,Имя по отдельности, затем фунция должна вернуть данные в одной строке в формате:
"ФАМИЛИЯ Имя*
"""
# def edit_name():
#     surname=str(input(f'Enter your surname:')).upper()
#     name=str(input(f'Enter your name:')).title()
#     return f'{surname} {name}'
# print(edit_name())

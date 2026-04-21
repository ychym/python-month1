data_tuple = ('h', 6.13, 'C', 'e', 'T', True, 'k', 'e', 3, 'e', 1, 'g')

'''1-jolu jalgyz for()'''
#bul misal uchun 1 for mn ishtegen pros-bat jana az es, cons-koddun kolomu chon
# data_list = list(data_tuple)
# letters=[]
# numbers=[]
# for item in data_list:
#     if type(item) == str:
#         letters.append(item)
#     else:
#         numbers.append(item)
# print(numbers)
# print(letters)

'''2-jolu List comprehension'''
#pros-koddun kolomu az, cons-for() 2jolu ishteit
letters=[item for item in data_tuple if type(item)==str]
numbers=[item for item in data_tuple if type(item)!=str]

del numbers[0]#6.13tu ochuruu
true=numbers.pop(0)#True ochurup,ozgormogo yigaruu
letters.append(true)#True letters ge koshuu
numbers.insert(1,2)
numbers.sort()
letters.reverse()
letters[1]='G'
letters[-2]='c'
numbers_sq=[item**2 for item in numbers]
print(tuple(letters))
print(tuple(numbers_sq))

# задание↓
# 1.Создать два пустых списка letters и numbers
# 2.Пройтись циклом for по кортежу data_tuple, добавить все строки в список letters, а всё остальное в numbers.
# 3.Из списка numbers удалить число 6.13 и переместить True в конец списка letters, затем вставить число 2 между 3 и 1
# 4.Отсортировать numbers, реверсировать letters и изменить пару букв в letters.
# 5.Измените список numbers в список квадратов своих же чисел
# 6.Преобразовать списки numbers и letters в кортежи


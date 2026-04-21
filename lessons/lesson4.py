# Урок 4. Списки, кортежи.  Индексы и срезы.
# Встроенные функции к наборам элементов.
# Списковое включение List comprehension→the meaning as a word "the ability to understand something" 理解;
#        -Тизмелер (list→called in python), кортеждер (tuple).
#        Индекстер жана кесиндилер (срездер).
#         Элементтер жыйындысы менен иштеген камтылган функциялар.
#         Тизмелик генерация (List comprehension).


'''кортеждер (tuple)'''

#bul tizmenin br tuugany, aiyrmasy ozgorto albaybyz.
#ozgortuugo bolbogon maalymattar uchun koldonulat

# numbers=12,45,89#bul kortej , mn numbers=12, bolso tuple,numbers=12 bolso int
# numbers=list(numbers)#kortejdi tizmege ailantuu
# numbers=tuple(numbers)#tizmeni kortejge ailantuu

'''tizme'''
# numbers=[12,42,45,78,66]
# print(numbers)
'''Тизмелик генерация (List comprehension)[object cycle condition]'''#bul jany tizmeni tuzuunun onoi kyska jolu
# numbers2=[num+5 for num in numbers]
# print(numbers2)
# numbers3=[num for num in numbers if num<60]
# print(numbers3)

'''Встроенные функции'''
# print(len(numbers))#uzundugu 5 san bar
# print(max(numbers))#max number
# print(min(numbers))#min number
# print(sum(numbers))#summary of numbers

#1)make a list of 6 cities
#2)otsortiruite obratnom poryadke
#3)proytis siklom for po spisku
# i bybesti tr goroda,kotorye nachinayutsya s bukvy 'a'
#cities=['bishkek','tashkent','almaty','osh','tokyo','new york']
# cities.sort()
# cities.reverse()
# print(cities)
# for city in cities:#1st method
#     if city[0]=='a':
#         print(city)

# cities2=[city for city in cities if city[0]=='a']#2nd method with List comprehension koldongondo
# print(cities2)
'''delete'''
# numbers.remove(45)#maanisi boyuncha ochurot
# numbers.pop(1)#indeksi boyuncha ochurot
# delete=numbers.pop(1)#pop() maanini tizmeden ocurot birok pop()to saktaitсиз өчүрүлгөн элементти өзгөрмөгө сактап, кийин колдоно аласыз
# print(delete)
# del numbers[-1]#pop()ton ayirmasy ozuno saktabait.Индекс же кесим (slice) аркылуу өчүрөтdel san_tizme[1:3]
# numbers.clear()#tizmeni toluk tazalait
# print(numbers)

'''edit'''
# numbers.sort()#kichineden chongo sorttoo
# numbers.reverse()#tizmeni teskeri katardan
# numbers[2]=15#2indekstegi sandyn maanisin 15ke ozgortuu

'''add'''
# numbers.append(97)#en ayagyna koshuu
# numbers.insert(2,35)#korsotulgon jerge koshuu except last one
# numbers.extend([12,45,78])#bashka tizmeni koshuu
# numbers+=([12,45,78])#extend()ke okshosh

'''кесиндилер (срездер)'''
# print(numbers[2:])#boshtuk ayagyna cheyin degendi bildiret=[2:5]
# print(numbers[:2])
# print(numbers[::2])
# print(numbers[::-1])
# print(numbers[::])
# print(numbers[1:3])
# print('Tokyo'[:3])

'''Индекстер'''
# print(numbers[0])
# print(numbers[3])
# print(numbers[-1])
# print(numbers[-2])
# print('Yrysgul'[-2])
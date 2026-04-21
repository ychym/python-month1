# Урок 3. Операторы: принадлежности, назначения. Циклы;
#        -Операторлор: таандыктык (принадлежность), ыйгаруу (назначение). Циклдер.

"""Цикл for"""
# for number in range(1,11):
#     print(number)
#     if number==7:
#         break
#     if number%2==0:
#         continue
#     print(number)


"""" Цикл while"""
#lesson2 nu while mn jasa 12jolu
# lesson2
# while True:
#
#     time = input("Enter the time of the day:").lower()
#     if time=='stop':
#         break
#     if time == 'morning' or time == 'tan':
#         print('Good Morning')
#     elif time == 'afternoon' or time == 'kun':
#         print('Good Afternoon')
#     elif time == 'evening' or time == 'kech':
#         print('Good Evening')
#     else:
#         print('Hello')



# counter=0
# while counter<10:
#     counter+=1
# if counter==5:
#     break
# if counter in (1,3,5,7):
#     continue



""""Оператор ыйгаруу (назначение)"""
# word='python'
# word+='geeks'
# word*=2
# print(word)

# number=5
# #number=number+4
# number+=4
# number-=3
# number**=3#daraja
# number//=1#bolundu
# print(number)
# number%=3#kaldyk
# print(number)

"""Оператор таандыктык(принадлежность)"""
# print('p' in 'python')
# print('s' in 'python')
# print(5 in range(1,15))#range de akyrky san koshulbait ereje boyuncha
# print(20 in range(1,15))

# Is there letter 'a' in your name?
# Is your birth year between 1999 and 2009?
import unicodedata
yourname=unicodedata.normalize("NFKD",input("Enter your name: ")).lower()
birthyear=int(input("Enter your birth year: "))
print('a' in yourname)
print(birthyear in range(1997,2010))
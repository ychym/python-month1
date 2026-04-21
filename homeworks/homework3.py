n=0
i=0
s=0
word = (input("Enter any word in latin or cyrillic:"))
vowels = 'aeiouyAEIOUYаеёиоуыэюяАЕЁИОУЫЭЮЯ'
while n < len(word):
    if word == "Stop":
        break
    elif word[n] in vowels:#word[n] ar bir tamgaga jetuu.Mis.:Salam. word[0]=S,word[1]=a
       i+=1
    else:
        s+=1
    n+=1
print(f'Word: {word}')
print(f'Number of letters: {n}')
print(f'Number of vowels: {i}')
print(f'Number of consonants: {s}')
print(f'Vowels/consonants: {round(s/n*100,2)}%/{round(i/n*100,2)}%')#mis.:round(10/3,2) uturdon kiyin 2sanga cheyin tegerektoo

# 1.Программа должна работать в цикле while с возможностью выхода (break)
# 2.Запрашивать у пользователя любое слово на латинице или кириллице
# 3.Считывать строчные и прописные буквы (большие и маленькие)
# 4.Вывести общее количество букв в данном слове
# 5.Вывести количество согласных и гласных букв
# 6.Вывести процентное соотношение гласных и согласных букв  в дробном числе (до двух цифр после точки)








# Урок 7. Lambda функции. Обработка исключений;
#        -Lambda функциялары. Катачылыктарды (исключение) иштетүү.

#lambda parameters:expression
# lambda_f=lambda n1,n2:n1*n2
# print(lambda_f(2,3))#lambda tez chygaryluuchu maselelerde koldonulat
# print(type(lambda_f))
#
# def def_f(n1,n2):#def kyiyn jana masshtabduu,importable maselerde koldonulat
#     return n1*n2
# print(def_f(2,3))
# print(type(def_f))

# using def function
# def up_first_letter(word:str)->str:
#     return word.title()
# using lambda↓
# up_first_letter=lambda word:word.title()
#
#
# def show_words(func,objects):
#     for i in objects:
#         print(func(i))
# words=['python','kyrgyzstan','goodluck']
# show_words(up_first_letter,words)
# show_words(len,words)

#sorted(),filter(),map()
# words=['python','kyrgyzstan','goodluck','kitep','salam']
# print(words)
# sorted_words=sorted(words,key=lambda word:word[-1])#sozdun akyrky tamgasy
# print(sorted_words)

words=['python','kyrgyzstan','goodluck','kitep','salam']
print(words)
map_words=list(map(lambda word:word*2,words))
print(map_words)
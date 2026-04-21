data = ("O!", "Megacom", "0705", "Beeline", "0550", "0770", "Katel", "0510", "Fonex", "0543")
designations=[]
codes=[]
for item in data:
    if item[0].isdigit():
        codes.append(item)
    else:
        designations.append(item)
#while↓
operators={}
i=0
while i<len(designations):
    operators[designations[i]]={codes[i]}
    i+=1
del operators["Katel"]
del operators["Fonex"]

operators["O!"].update("0700","0500")
operators["Megacom"].update("0990","0555")
operators["Beeline"].update("0222","0777")
#dict(),zip()↓
#operators=dict(zip(designations,codes))

print(operators)


# Создать два пустых списка designations и codes
# Пройтись циклом for по кортежу data, добавить наименования компаний в designations и коды в codes
# Создать словарь operators на основе списков designations и codes c помощью цикла while или встроенных функций dict() и zip() ,
# где ключами будут названия компаний а значениями коды содержащиеся в множестве.
# Удалить нефункционирующие операторы из словаря operators. (Katel, Fonex)
# Добавить/Обновить к уже существующим номерам (О!, Мега и Билайна) пару кодов на своё усмотрение.
# (В начале будет только один код, нужно пересохранить его в сэте)
# В итоге вывести на экран наименования операторов и соответствующие номера в таком виде (в паре ключ-значение):

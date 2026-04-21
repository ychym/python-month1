birthday=int(input("Enter your birthday:"))
birthmonth=int(input("Enter your birthmonth:"))
#data tuuralygyn teksheruuchu if()↓
if (birthday<1 or birthday>31
        or birthmonth>12 or birthmonth<1
        or (birthday==30 and birthmonth==2)
        or (birthday==31 and (birthmonth==4 or birthmonth==6 or birthmonth==9 or birthmonth==11))):
    print("Your birthday is not valid!"
          "0.04, 32.05, 32 May, 31 June, 30 February, etc., are considered invalid dates.")
    birthday=int(input("Enter your birthday again:"))
    birthmonth=int(input("Enter your birthmonth again:"))
#zodiac belgilerin tabuuchu if()↓
if (birthday>=21 and birthmonth==3) or (birthday<=20 and birthmonth==4):
    print("Овен")
elif (birthday>=21 and birthmonth==4) or (birthday<=21 and birthmonth==5):
    print("Телец")
elif (birthday>=22 and birthmonth==5) or (birthday<=21 and birthmonth==6):
    print("Близнецы")
elif (birthday>=22 and birthmonth==6) or (birthday<=22 and birthmonth==7):
    print("Рак")
elif (birthday>=23 and birthmonth==7) or (birthday<=21 and birthmonth==8):
    print("Лев")
elif (birthday>=22 and birthmonth==8) or (birthday<=23 and birthmonth==9):
    print("Дева")
elif (birthday>=24 and birthmonth==9) or (birthday<=23 and birthmonth==10):
    print("Весы")
elif (birthday>=24 and birthmonth==10) or (birthday<=22 and birthmonth==11):
    print("Скорпион")
elif (birthday>=23 and birthmonth==11) or (birthday<=22 and birthmonth==12):
    print("Стрелец")
elif (birthday>=23 and birthmonth==12) or (birthday<=20 and birthmonth==1):
    print("Козерог")
elif (birthday>=21 and birthmonth==1) or (birthday<=19 and birthmonth==2):
    print("Водолей")
elif (birthday>=20 and birthmonth==2) or (birthday<=20 and birthmonth==3):
    print("Рыбы")


# homework2
# Программа должна запрашивать у пользователя день и месяц рождения, затем выводить на экран соответствующий знак зодиака.
# 1.В случае неверного ввода дней и месяцев вывести на экран подсказку корректного ввода.
# 2.Программа должна работать исключительно по соответствию с календарем. (0.04, 32.05, 0 апреля, 32 мая, 31 июня, 30 февраля -  считается неправильно введенной датой)
# 3.Дни и месяцы вводить в числах, как в примере на картинках.

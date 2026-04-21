# Урок 2. Логический тип данных. Операторы: условные, сравнения, логические;
#        -Логикалык берилиш түрү. Операторлор: шарттык, салыштыруу, логикалык.
time=input("Enter the time of the day:").lower()
if time=='morning' or time=='tan':
    print('Good Morning')
elif time =='afternoon' or time=='kun':
    print('Good Afternoon')
elif time=='evening' or time=='kech':
    print('Good Evening')
else:
        print('Hello')
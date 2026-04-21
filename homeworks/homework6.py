
def check_password(password):
    numbers = '0123456789'
    characters = "!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~"
    upper_letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    lower_letters = upper_letters.lower()
    count=0
    char_num = False
    letter_char = False
    letter_upper = False
    letter_lower = False

    for letter in password:
        if letter in numbers:
            char_num=True
        elif letter in characters:
            letter_char=True
            count+=1
        elif letter in upper_letters:
            letter_upper=True
        elif letter in lower_letters:
            letter_lower=True
    if len(password)>6 and char_num==True and letter_char==True and letter_upper==True and letter_lower==True and count==2:
        return True
    else:
        return False

print(check_password(input(f'Enter your password: ')))

"""
Написать функцию, проверяющую надежность пароля.

Функция должна возвращать True
  -если пароль содержит от 6 символов
  -если пароль состоит из цифр, а также заглавных и строчных букв
  -если в пароле есть 2 символа
В противном случае вернуть False.
	(Примеры надежного пароля: $PassW/12, 3gT*5?O, k2-iR!49;
Примеры недопустимого пароля: 12345, password, ???!!!)

"""


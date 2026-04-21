keywords_list = """False               class               from                or
None                continue            global              pass
True                def                 if                  raise
and                 del                 import              return
as                  elif                in                  try
assert              else                is                  while
async               except              lambda              with
await               finally             nonlocal            yield
break               for                 not """.split()
#.split() — бул текстти (string) бөлүктөргө бөлүп, тизмеге (list) айландыруучу функция.
# Элестетсеңиз, сизде бир сүйлөм бар, сиз аны ар бир сөзү боюнча бөлүп чыккыңыз келет.
yes=0
no=0
d_keyword={}
for keyword in keywords_list:
  answer = int(input(f'Enter answer between 0~10.Do you know keyword "{keyword}"?-'))
  if answer not in range(0,10+1):
      print("Error!Rerun and enter correct answer in range 0~10!!!")
      break
  elif answer ==0:
      no+=1
  elif answer in range(1,10+1):
      yes+=1
      d_keyword.update({keyword:answer})

print(f'Oбщее количество:{len(keywords_list)}')
print(f'Mы прошли:{yes}')
print(f'Mы не прошли:{no}')
print(f'{yes*100/len(keywords_list):.0f}%')
print(f'{no*100/len(keywords_list):.0f}%')

keywords_list2=sorted(d_keyword.items(), key=lambda x: x[1], reverse=True)
print("Most frequent keywords:")
for keyword,answer in keywords_list2:
    print(f'{keyword}: {answer}')

# - общее количество?
# - сколько мы прощли?
# - сколько не прошли?
# - процентное соотношение?
# - какие слова лучше запомнились, отcортировать по мере освоения!

# C:\Users\Ismanova\PyCharmMiscProject\.venv\Scripts\python.exe C:\Users\Ismanova\PyCharmMiscProject\homework8.py
# Enter answer between 0~10.Do you know keyword "False"?-8
# Enter answer between 0~10.Do you know keyword "class"?-2
# Enter answer between 0~10.Do you know keyword "from"?-6
# Enter answer between 0~10.Do you know keyword "or"?-10
# Enter answer between 0~10.Do you know keyword "None"?-8
# Enter answer between 0~10.Do you know keyword "continue"?-7
# Enter answer between 0~10.Do you know keyword "global"?-0
# Enter answer between 0~10.Do you know keyword "pass"?-4
# Enter answer between 0~10.Do you know keyword "True"?-8
# Enter answer between 0~10.Do you know keyword "def"?-10
# Enter answer between 0~10.Do you know keyword "if"?-10
# Enter answer between 0~10.Do you know keyword "raise"?-0
# Enter answer between 0~10.Do you know keyword "and"?-10
# Enter answer between 0~10.Do you know keyword "del"?-8
# Enter answer between 0~10.Do you know keyword "import"?-0
# Enter answer between 0~10.Do you know keyword "return"?-7
# Enter answer between 0~10.Do you know keyword "as"?-5
# Enter answer between 0~10.Do you know keyword "elif"?-10
# Enter answer between 0~10.Do you know keyword "in"?-9
# Enter answer between 0~10.Do you know keyword "try"?-4
# Enter answer between 0~10.Do you know keyword "assert"?-0
# Enter answer between 0~10.Do you know keyword "else"?-9
# Enter answer between 0~10.Do you know keyword "is"?-0
# Enter answer between 0~10.Do you know keyword "while"?-8
# Enter answer between 0~10.Do you know keyword "async"?-0
# Enter answer between 0~10.Do you know keyword "except"?-5
# Enter answer between 0~10.Do you know keyword "lambda"?-7
# Enter answer between 0~10.Do you know keyword "with"?-0
# Enter answer between 0~10.Do you know keyword "await"?-0
# Enter answer between 0~10.Do you know keyword "finally"?-5
# Enter answer between 0~10.Do you know keyword "nonlocal"?-0
# Enter answer between 0~10.Do you know keyword "yield"?-0
# Enter answer between 0~10.Do you know keyword "break"?-8
# Enter answer between 0~10.Do you know keyword "for"?-8
# Enter answer between 0~10.Do you know keyword "not"?-8
# Oбщее количество:35
# Mы прошли:25
# Mы не прошли:10
# 71%
# 29%
# Most frequent keywords:
# or: 10
# def: 10
# if: 10
# and: 10
# elif: 10
# in: 9
# else: 9
# False: 8
# None: 8
# True: 8
# del: 8
# while: 8
# break: 8
# for: 8
# not: 8
# continue: 7
# return: 7
# lambda: 7
# from: 6
# as: 5
# except: 5
# finally: 5
# pass: 4
# try: 4
# class: 2
#
# Process finished with exit code 0

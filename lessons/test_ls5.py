'''First task↓'''

# while True:
#     color = input("Enter traffic light color or 'Stop' to break the cycle:").lower()
#     print(color)
#     if color=='stop':
#         break
#     elif color=='red':
#         print("Stop!")
#     elif color=='green':
#         print("Go!")
#     elif color=='yellow':
#         print("Warning!")
#     else:
#         print("It's not a traffic light color!")

'''Second task↓'''

i=0
exp_weekday=0
#while
while i<7:
    exp_weekday+=int(input(f"Enter exp. for day {i+1}:"))
    i+=1
# for
# for i in range(7):
#     exp_weekday+=int(input(f"Enter exp. for day {i+1}:"))
#     i+=1
print(f'Sum = {exp_weekday}')
print(f'Average_exp = {exp_weekday//i}')

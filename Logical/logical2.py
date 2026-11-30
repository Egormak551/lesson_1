from time import process_time_ns

First_number = int(input())
Last_number = int(input())
Even_count = 0
Odd_count = 0
#Пока последнее число больше первого, определяю чётное оно или нечётное, после чего уменьшаю его на 1 и повторяю цикл.
while Last_number > First_number:
    #Добавляю чётное число в сумму чётных чисел.
    if Even_count %2 == 0:
        Even_count += Last_number
        Last_number -= 1
    #Добавляю нечётное число в сумму нечётных чисел.
    else:
        Odd_count += Last_number
        Last_number -= 1
#Вывожу разность суммы чётных чисел и суммы нечётных чисел.
print(Even_count - Odd_count)
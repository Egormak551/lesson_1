result = int(input("Введите натуральное число."))
if result == 0:
    print("Ноль не натуральное число")
    exit()
result += 1
number = 1
count = 2
while count != result or count > result:
    print(number,"-", count)
    number -= count
    print("=",number,"(",count,")")
    count += 1
    if count == result or count > result:
        print(number)
        exit()
    print(number,'+', count)
    number += count
    print("=",number,"(",count,")")
    count += 1
    if count == result or count > result:
        print(number)
        exit()
print(number)
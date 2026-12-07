number = int(input("Введите натуральное число, которое необходимо умножить."))
if number != 0:
    for multiplier in range(1,11):
        result = number*multiplier
        print(number,"*",multiplier,"=",result)
    else:
        print("Любое число при умножении на ноль будет равно нулю.")
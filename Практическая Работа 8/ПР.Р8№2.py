from struct import pack_into

result = 0
for score in range (1,11):
    number = int(input("Введите натуральное число."))
    if number%2 == 0 and number != 0:
        result += 1
if result == 10:
    print("YES")
else:
    print("NO")


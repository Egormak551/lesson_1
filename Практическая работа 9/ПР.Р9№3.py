cost = int(input("Введите цену услуги"))
coin1 = 0
coin2 = 0
coin3 = 0
coin4 = 0

while not cost < 25:
    cost -= 25
    coin4 += 1
while not cost < 10:
    cost -= 10
    coin3 += 1
while not cost < 5:
    cost -= 5
    coin2 += 1
while not cost < 1:
    cost -= 1
    coin1 += 1
print(coin1,"монета(ы) номиналом 1.")
print(coin2,"монета(ы) номиналом 5.")
print(coin3,"монета(ы) номиналом 10.")
print(coin4,"монета(ы) номиналом 25.")

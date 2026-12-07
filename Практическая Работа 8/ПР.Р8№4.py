population = int(input("Введите популяцию: "))
input_multiply_population = int(input("Введите процент умножения популяции в день: "))
input_last_day_population = int(input("Введите кол-во дней для популяции: "))
day_population = 0
input_multiply_population /= 100
multiply_population = 1 +input_multiply_population
last_day_population = input_last_day_population
print(f"День:{day_population:.0f} Текущая популяция {population:.0f}.")
while day_population != last_day_population:
    population *= multiply_population
    day_population += 1
    print(f"День:{day_population:.0f} Текущая популяция {population:.0f}.")
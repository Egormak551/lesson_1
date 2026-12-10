order_name = ""
people_between_order = 0
input("Вводите имена людей в очереди по порядку.")
while order_name != "Александра":
    order_name = input("Продолжайте: ")
    if order_name == "Левон":
        print("По условиям задачи Левон должен идти в очереди позже Александры, а её ещё не было... Или это просто его тёска?")
while order_name != "Левон":
    order_name = input("Продолжайте: ")
    if order_name == "Александра":
        print("Ещё одна Александра? Совпадение.")
        people_between_order += 1
    else:
        people_between_order +=1
print("Между Левоном и Александрой, в очереди ещё",people_between_order-1,"человек.")
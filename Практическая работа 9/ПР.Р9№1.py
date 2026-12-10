current_number = int(input("Введите число"))
first_exception = 4
second_exception = 16
third_exception = 77
score = 1
i = 17
print(score)
while score != current_number:
    if score != first_exception and score != second_exception and score != third_exception:
        score += 1
        print(score)
        #print(first_exception)
    elif first_exception != 9:
        score += 1
        #print("Скрыто",score,first_exception)
        first_exception += 1
    elif score != second_exception and score != third_exception:
        score += 1
        print(score)
        #print(second_exception)
    elif second_exception != 37:
        score += 1
        #print("Скрыто", score, second_exception)
        second_exception += 1
    elif score != third_exception:
        score += 1
        print(score)
        #print(third_exception)
    elif third_exception != 87:
        score += 1
        #print("Скрыто", score, third_exception)
        third_exception += 1
    elif score != current_number:
        score += 1
        print(score)
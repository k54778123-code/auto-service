def repair_cost(hours, rate):
    if hours <= 0:
        result = "Ошибка: часы"
    elif rate <= 0:
        result = "Ошибка: тариф"
    else:
        result = hours * rate
    return result

try:
    hours = int(input("Часы работы: "))
    rate = int(input("Тариф, руб./ч: "))
    result = repair_cost(hours, rate)
    print(result)
except ValueError:
    print("Ошибка: необходимо ввести целое число")


hours = int(input("Часы работы: "))
rate = int(input("Тариф, руб./ч: "))
if hours <= 0:
    result = "Ошибка: часы"
elif rate <= 0:
    result = "Ошибка: тариф"
else:
    result = hours * rate
print(result)

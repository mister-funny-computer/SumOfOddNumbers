sum = 0

for i in range(10):
    if i % 2  == 0:
        print(f"i = {i}, пропускаем так как оно чётное")
    else:
        sum = sum + i
        print(f"i = {i}, sum = {sum}")

print(f"Итоговая сумма нечётных чисел от 1 до 10: {sum}")


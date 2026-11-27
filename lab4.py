print("Введите элементы массива через пробел:") #ввод данных
arr = list(map(int, input().split()))

even = [x for x in arr if x % 2 == 0]           #деление на чётные и нечётные
odd = [x for x in arr if x % 2 != 0]

even.sort()                                     #Сортировка
odd.sort()

print(f"\nЧётные (по возрастанию): {even}")    #вывод данных
print(f"Нечётные (по возрастанию): {odd}")
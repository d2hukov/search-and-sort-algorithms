# bubble_sort

arr = list(map(int, input("Введіть масив: ").split()))
n = len(arr)
count = 0

for i in range(n):
    for j in range(0, n-i-1):
        count += 1 # порівняння
        if arr[j] > arr[j+1]:
            arr[j], arr[j+1] = arr[j+1], arr[j]
            print(f"Проміжний результат: {arr}, кроків: {count}")

print(f"Відсортований масив: {arr}, всього кроків: {count}")

# linear_sort

arr = list(map(int, input("Введіть масив: ").split()))
count = 0
for i in range(1, len(arr)):
    key = arr[i]
    j = i-1
    while j >= 0 and arr[j] > key:
        count += 1  # порівняння
        arr[j+1] = arr[j]
        j -= 1
        print(f"Проміжний результат: {arr}, кроків: {count}")
    arr[j+1] = key
    count += 1  # вставка

print(f"Відсортований масив: {arr}, всього кроків: {count}")

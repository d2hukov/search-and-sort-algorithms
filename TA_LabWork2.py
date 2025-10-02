# linear_search

def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

arr = list(map(int, input("Введіть елементи масиву через пробіл: ").split()))
target = int(input("Введіть число для пошуку: "))

index = linear_search(arr, target)

if index != -1:
    print(f"Число {target} знайдено на позиції {index}")
else:
    print(f"Число {target} не знайдено")


# binary_search

def binary_search(arr, target):

    left = 0
    right = len(arr) - 1

    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


arr = list(map(int, input("Введіть елементи масиву через пробіл: ").split()))
arr.sort()

target = int(input("Введіть число для пошуку: "))

index = binary_search(arr, target)

if index != -1:
    print(f"Число {target} знайдено у відсортованому масиві {arr} на позиції {index}")
else:
    print(f"Число {target} не знайдено")


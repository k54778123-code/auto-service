def linear_search(codes, target):
    i = 0
    while i < len(codes):
        if codes[i] == target:
            return i
        i += 1
    return -1

def binary_search(codes, target):
    left = 0
    right = len(codes) - 1
    while left <= right:
        mid = (left + right) // 2
        if codes[mid] == target:
            return mid
        if codes[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1

def two_ended_search(codes, target):
    left = 0
    right = len(codes) - 1
    while left <= right:
        if codes[left] == target:
            return left
        if codes[right] == target:
            return right
        left += 1
        right -= 1
    return -1

if __name__ == "__main__":
    codes = [101, 114, 132, 145, 167]
    target = int(input("Номер заказа-наряда: "))
    print("Последовательный поиск:", linear_search(codes, target))
    print("Двоичный поиск:", binary_search(codes, target))
    print("Двусторонний поиск:", two_ended_search(codes, target))

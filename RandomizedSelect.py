import random

def partition(A, p, r):
    x = A[r]
    i = p - 1
    for j in range(p, r):
        if A[j] <= x:
            i += 1
            A[i], A[j] = A[j], A[i]
    A[i + 1], A[r] = A[r], A[i + 1]
    return i + 1

def randomized_partition(A, p, r):
    i_rand = random.randint(p, r)
    A[r], A[i_rand] = A[i_rand], A[r]
    return partition(A, p, r)

def randomized_select(A, p, r, i):
    if p == r:
        return A[p]

    q = randomized_partition(A, p, r)
    k = q - p + 1

    if i == k:
        return A[q]
    elif i < k:
        return randomized_select(A, p, q - 1, i)
    else:
        return randomized_select(A, q + 1, r, i - k)

try:

    A = list(map(int, input("Введіть масив (через пробіл): ").split()))
    if not A:
        print("Масив порожній!")
        exit()

    target_i = int(input(f"Яку порядкову статистику знайти? (1..{len(A)}): "))

    if 1 <= target_i <= len(A):
        result = randomized_select(A[:], 0, len(A) - 1, target_i)
        print(f"Результат: {target_i}-а порядкова статистика — це {result}")
    else:
        print(f"Помилка: введіть число від 1 до {len(A)}!")

except ValueError:
    print("Помилка: потрібно вводити лише цілі числа!")
import random

def partition(A, p, r):
    x = A[r]
    i = p - 1
    for j in range(p, r):
        if A[j] <= x:
            i = i + 1
            A[i], A[j] = A[j], A[i]
    A[i + 1], A[r] = A[r], A[i + 1]
    return i + 1

def randomized_partition(A, p, r):
    i_rand = random.randint(p, r)
    A[r], A[i_rand] = A[i_rand], A[r]
    return partition(A, p, r)

def quick_sort(A, p, r, choice, is_first_step=False):
    if p < r:
        if choice == '1':
            if is_first_step:
                print(f"\nПоточний підмасив для розбиття: {A[p:r + 1]}")
                idx = int(input(f"Оберіть індекс опорного елемента серед [{p}...{r}]: "))
                A[r], A[idx] = A[idx], A[r]
                q = partition(A, p, r)
            else:
                q = partition(A, p, r)
        else:
            q = randomized_partition(A, p, r)

        quick_sort(A, p, q - 1, choice, False)
        quick_sort(A, q + 1, r, choice, False)


try:
    A = list(map(int, input("Введіть масив: ").split()))
    if not A:
        print("Масив порожній!")
        exit()

    print("\nОберіть як сортувати:")
    print("1 — Перший опорний вручну, далі — останній елемент")
    print("2 — Повністю рандомайзер (на кожному кроці)")
    choice = input("Ваш вибір (1 або 2): ")

    if choice not in ['1', '2']:
        print("Помилка: потрібно обрати 1 або 2")
        exit()
    print(f"\nМасив: {A} (індекси від 0 до {len(A) - 1})")
    p_idx = int(input("Введіть початковий індекс (p): "))
    r_idx = int(input("Введіть кінцевий індекс (r): "))

    if 0 <= p_idx <= r_idx < len(A):
        quick_sort(A, p_idx, r_idx, choice, is_first_step=True)
        print(f"\nРезультат: {A}")
    else:
        print("Помилка: індекси поза межами масиву!")

except ValueError:
    print("Помилка: введіть цілі числа")
except IndexError:
    print("Помилка: ви ввели індекс, якого не існує")
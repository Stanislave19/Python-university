def counting_sort_for_radix(A, exp):
    n = len(A)
    B = [0] * n
    C = [0] * 10

    for i in range(n):
        digit = (A[i] // exp) % 10
        C[digit] += 1

    for i in range(1, 10):
        C[i] += C[i - 1]

    for i in range(n - 1, -1, -1):
        digit = (A[i] // exp) % 10
        B[C[digit] - 1] = A[i]
        C[digit] -= 1

    return B


def radix_sort(A):
    """"""""""
    print(f"Початковий стан: {A}")

    A = counting_sort_for_radix(A, 100)
    print(f"Після сотень (exp=100):  {A}")

    A = counting_sort_for_radix(A, 10)
    print(f"Після десятків (exp=10): {A}")

    A = counting_sort_for_radix(A, 1)
    print(f"Після одиниць (exp=1):   {A}") 
    329, 355, 436, 457, 657, 720, 839
    """""""""
    if not A:
        return A

    max_val = A[0]
    for x in A:
        if x > max_val:
            max_val = x

    exp = 1
    while max_val // exp > 0:
        A = counting_sort_for_radix(A, exp)
        exp *= 10
    return A


def main():
    try:
        A = list(map(int, input("Введіть масив (через пробіл): ").split()))

        if not A:
            print("Масив порожній!")
            exit()

        for num in A:
            if num < 0:
                print("Помилка: використання від'ємних чисел.")
                exit()

        print(f"Початковий масив: {A}")

        result = radix_sort(A)

        print(f"Відсортований масив: {result}")

    except ValueError:
        print("Помилка: введіть лише невід'ємні числа!")


if __name__ == "__main__":
    main()
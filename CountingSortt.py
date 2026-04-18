def CountingSort(A, k):
    n = len(A)
    B = [0] * n
    C = [0] * (k + 1)

    for j in range(n):
        C[A[j]] += 1

    for i in range(1, k + 1):
        C[i] += C[i - 1]

    for j in range(n - 1, -1, -1):
        B[C[A[j]] - 1] = A[j]
        C[A[j]] -= 1

    return B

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

        k = max(A)

        print(f"\nПочатковий масив: {A}")
        print(f"Максимальне число (k): {k}")

        B = CountingSort(A, k)

        print(f"Відсортований масив: {B}\n")

    except ValueError:
        print("Помилка: потрібно вводити лише цілі числа!")


if __name__ == "__main__":
    main()
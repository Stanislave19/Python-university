def parent(i):
    return (i - 1) // 2

def left(i):
    return 2 * i + 1

def right(i):
    return 2 * i + 2

def max_heapify(arr, heap_size, i):
    """
    Відновлює властивість max-heap для вузла з індексом i.
    Передумова: ліве і праве піддерева вузла вже є max-heap.
    Якщо A[i] менше за нащадка — міняємо місцями і йдемо вниз.
    Час роботи: O(log n)
    """
    l = left(i)
    r = right(i)
    largest = i  # припускаємо, що поточний вузол — найбільший

    # Перевіряємо лівого нащадка
    if l < heap_size and arr[l] > arr[largest]:
        largest = l

    # Перевіряємо правого нащадка
    if r < heap_size and arr[r] > arr[largest]:
        largest = r

    # Якщо найбільший — не поточний вузол, міняємо і продовжуємо
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]   # обмін
        max_heapify(arr, heap_size, largest)           # рекурсивно вниз


def build_max_heap(arr):
    """
    Будує max-heap з довільного масиву.
    Починаємо з останнього не-листка і йдемо до кореня.
    Листки (індекси від n//2 до n-1) вже є тривіальними пірамідами.
    Час роботи: O(n)
    """
    n = len(arr)
    # Останній не-листок знаходиться за індексом n//2 - 1
    for i in range(n // 2 - 1, -1, -1):
        max_heapify(arr, n, i)

def min_heapify(arr, heap_size, i):
    """
    Відновлює властивість min-heap для вузла з індексом i.
    Якщо A[i] більше за нащадка — міняємо місцями і йдемо вниз.
    Час роботи: O(log n)
    """
    l = left(i)
    r = right(i)
    smallest = i  # припускаємо, що поточний вузол — найменший

    # Перевіряємо лівого нащадка
    if l < heap_size and arr[l] < arr[smallest]:
        smallest = l

    # Перевіряємо правого нащадка
    if r < heap_size and arr[r] < arr[smallest]:
        smallest = r

    # Якщо найменший — не поточний вузол, міняємо і продовжуємо
    if smallest != i:
        arr[i], arr[smallest] = arr[smallest], arr[i]  # обмін
        min_heapify(arr, heap_size, smallest)           # рекурсивно вниз


def build_min_heap(arr):
    """
    Будує min-heap з довільного масиву.
    Час роботи: O(n)
    """
    n = len(arr)
    for i in range(n // 2 - 1, -1, -1):
        min_heapify(arr, n, i)

def heap_sort(arr, ascending=True):
    n = len(arr)

    if ascending:
        # --- Сортування за ЗРОСТАННЯМ через max-heap ---
        build_max_heap(arr)
        heap_size = n
        for i in range(n - 1, 0, -1):
            # Максимум (корінь) ставимо в кінець
            arr[0], arr[i] = arr[i], arr[0]
            heap_size -= 1
            # Відновлюємо heap для зменшеного масиву
            max_heapify(arr, heap_size, 0)
    else:
        # --- Сортування за СПАДАННЯМ через min-heap ---
        build_min_heap(arr)
        heap_size = n
        for i in range(n - 1, 0, -1):
            # Мінімум (корінь) ставимо в кінець
            arr[0], arr[i] = arr[i], arr[0]
            heap_size -= 1
            # Відновлюємо heap для зменшеного масиву
            min_heapify(arr, heap_size, 0)


def print_array(arr, label="Масив"):
    print(f"{label}: {arr}")



def input_array():
    raw = input("  Введіть числа через пробіл: ")
    try:
        arr = list(map(int, raw.split()))
        if len(arr) == 0:
            raise ValueError
        return arr
    except ValueError:
        print("  [!] Помилка вводу. Спробуйте ще раз.")
        return input_array()

def show_menu():
    """Виводить меню програми."""
    print("  1. Ввести масив")
    print("  2. Побудувати Max-Heap (незростаюча)")
    print("  3. Побудувати Min-Heap (неспадна)")
    print("  4. Сортувати за ЗРОСТАННЯМ (HeapSort ↑)")
    print("  5. Сортувати за СПАДАННЯМ (HeapSort ↓)")
    print("  6. Показати поточний масив")
    print("  0. Вихід")
    print("-" * 45)


def main():
    original = []
    working  = []

    while True:
        show_menu()
        choice = input("  Ваш вибір: ").strip()

        if choice == "1":
            print("\n  [Введення масиву]")
            original = input_array()
            working = original.copy()
            print_array(working, "  Введено")

        elif choice == "2":
            if not original:
                print("\n  [!] Спочатку введіть масив (пункт 1).")
                continue
            working = original.copy()
            build_max_heap(working)
            print("\n  [Max-Heap побудовано]")
            print_array(working, "  Результат")
            print("  Властивість: кожен батько >= нащадків")
            print(f"  Максимум у корені: {working[0]}")

        elif choice == "3":
            if not original:
                print("\n  [!] Спочатку введіть масив (пункт 1).")
                continue
            working = original.copy()
            build_min_heap(working)
            print("\n  [Min-Heap побудовано]")
            print_array(working, "  Результат")
            print("  Властивість: кожен батько <= нащадків")
            print(f"  Мінімум у корені: {working[0]}")

        elif choice == "4":
            if not original:
                print("\n  [!] Спочатку введіть масив (пункт 1).")
                continue
            working = original.copy()
            print("\n  [HeapSort — за зростанням ↑]")
            print_array(original, "  До сортування ")
            heap_sort(working, ascending=True)
            print_array(working,  "  Після сортування")

        elif choice == "5":
            if not original:
                print("\n  [!] Спочатку введіть масив (пункт 1).")
                continue
            working = original.copy()
            print("\n  [HeapSort — за спаданням ↓]")
            print_array(original, "  До сортування ")
            heap_sort(working, ascending=False)
            print_array(working,  "  Після сортування")

        elif choice == "6":
            if not working:
                print("\n  [!] Масив порожній — спочатку введіть дані.")
            else:
                print()
                print_array(original, "  Оригінал")
                print_array(working,  "  Робочий ")

        elif choice == "0":
            print("\n  До побачення!\n")
            break

        else:
            print("\n  [!] Невідомий пункт. Введіть число від 0 до 6.")

if __name__ == "__main__":
    main()
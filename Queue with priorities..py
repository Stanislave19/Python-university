def parent(i):
    return (i - 1) // 2

def left(i):
    return 2 * i + 1

def right(i):
    return 2 * i + 2

def max_heapify(arr, heap_size, i):
    """Опускає A[i] вниз, поки не відновиться властивість max-heap."""
    l = left(i)
    r = right(i)
    largest = i

    if l < heap_size and arr[l] > arr[largest]:
        largest = l
    if r < heap_size and arr[r] > arr[largest]:
        largest = r

    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        max_heapify(arr, heap_size, largest)


def build_max_heap(arr):
    """Будує max-heap з довільного масиву за O(n)."""
    n = len(arr)
    for i in range(n // 2 - 1, -1, -1):
        max_heapify(arr, n, i)


def min_heapify(arr, heap_size, i):
    """Опускає A[i] вниз, поки не відновиться властивість min-heap."""
    l = left(i)
    r = right(i)
    smallest = i

    if l < heap_size and arr[l] < arr[smallest]:
        smallest = l
    if r < heap_size and arr[r] < arr[smallest]:
        smallest = r

    if smallest != i:
        arr[i], arr[smallest] = arr[smallest], arr[i]
        min_heapify(arr, heap_size, smallest)


def build_min_heap(arr):
    """Будує min-heap з довільного масиву за O(n)."""
    n = len(arr)
    for i in range(n // 2 - 1, -1, -1):
        min_heapify(arr, n, i)

def heap_max(arr):
    """
    Повертає максимальний елемент черги (не видаляє).
    Корінь max-heap = найбільший елемент.
    Час: O(1)
    """
    if len(arr) == 0:
        raise IndexError("Черга порожня")
    return arr[0]


def heap_extract_max(arr):
    """
    Видаляє і повертає максимальний елемент черги.
    Алгоритм:
      1. Запам'ятовуємо корінь (він і є максимум)
      2. Переносимо останній елемент на місце кореня
      3. Зменшуємо розмір heap (видаляємо останній)
      4. Відновлюємо властивість max-heap для нового кореня
    Час: O(log n)
    """
    if len(arr) == 0:
        raise IndexError("Черга порожня")

    max_val = arr[0]              # запам'ятовуємо максимум
    arr[0] = arr[len(arr) - 1]   # останній елемент → корінь
    arr.pop()                     # видаляємо останній (він тепер дублікат)
    max_heapify(arr, len(arr), 0) # відновлюємо heap зверху вниз
    return max_val


def heap_increase_key(arr, i, new_key):
    """
    Збільшує ключ елементу з індексом i до значення new_key.
    Алгоритм:
      1. Перевіряємо: новий ключ не може бути МЕНШЕ поточного
      2. Оновлюємо значення
      3. "Підіймаємо" елемент вгору, поки він більший за батька
         (протилежний напрямок до max_heapify — вгору, а не вниз)
    Час: O(log n)
    """
    if new_key < arr[i]:
        raise ValueError(f"Новий ключ {new_key} менше поточного {arr[i]}")

    arr[i] = new_key
    # Піднімаємо вгору поки батько менший за поточний вузол
    while i > 0 and arr[parent(i)] < arr[i]:
        arr[i], arr[parent(i)] = arr[parent(i)], arr[i]  # обмін з батьком
        i = parent(i)                                      # переходимо до батька


def max_heap_insert(arr, key):
    """
    Вставляє новий елемент з ключем key у max-heap.
    Алгоритм:
      1. Додаємо в кінець елемент -∞ (найменше можливе число)
      2. Викликаємо heap_increase_key — він "підніме" елемент
         на правильну позицію
    Час: O(log n)
    """
    arr.append(float('-inf'))              # додаємо -∞ в кінець
    heap_increase_key(arr, len(arr) - 1, key)  # збільшуємо до потрібного ключа

def heap_min(arr):
    """
    Повертає мінімальний елемент черги (не видаляє).
    Час: O(1)
    """
    if len(arr) == 0:
        raise IndexError("Черга порожня")
    return arr[0]


def heap_extract_min(arr):
    """
    Видаляє і повертає мінімальний елемент черги.
    Дзеркально симетрично до heap_extract_max.
    Час: O(log n)
    """
    if len(arr) == 0:
        raise IndexError("Черга порожня")

    min_val = arr[0]
    arr[0] = arr[len(arr) - 1]
    arr.pop()
    min_heapify(arr, len(arr), 0)
    return min_val


def heap_decrease_key(arr, i, new_key):
    """
    Зменшує ключ елементу з індексом i до значення new_key.
    Дзеркально симетрично до heap_increase_key.
    Алгоритм:
      1. Новий ключ не може бути БІЛЬШЕ поточного (обробка помилки)
      2. Оновлюємо значення
      3. "Підіймаємо" елемент вгору, поки він менший за батька
    Час: O(log n)
    """
    if new_key > arr[i]:
        raise ValueError(f"Новий ключ {new_key} більше поточного {arr[i]}")

    arr[i] = new_key
    # Піднімаємо вгору поки батько більший за поточний вузол
    while i > 0 and arr[parent(i)] > arr[i]:
        arr[i], arr[parent(i)] = arr[parent(i)], arr[i]
        i = parent(i)


def min_heap_insert(arr, key):
    """
    Вставляє новий елемент з ключем key у min-heap.
    Дзеркально симетрично до max_heap_insert.
    Час: O(log n)
    """
    arr.append(float('inf'))               # додаємо +∞ в кінець
    heap_decrease_key(arr, len(arr) - 1, key)  # зменшуємо до потрібного ключа

def print_array(arr, label="Черга"):
    """Виводить поточний стан черги."""
    print(f"  {label}: {arr}")


def input_array():
    """Зчитує масив чисел від користувача."""
    raw = input("  Введіть числа через пробіл: ")
    try:
        arr = list(map(int, raw.split()))
        if len(arr) == 0:
            raise ValueError
        return arr
    except ValueError:
        print("  [!] Помилка вводу. Спробуйте ще раз.")
        return input_array()


def show_menu(mode):
    kind = "MAX (незростаюча)" if mode == "max" else "MIN (неспадна)"
    print(f"  Черга з пріоритетами  [{kind}]")
    print("  1. Ввести масив і побудувати чергу")
    print("  2. Переключити режим MAX / MIN")
    print("  3. Переглянути максимум/мінімум (без видалення)")
    print("  4. Витягти максимум/мінімум (з видаленням)")
    print("  5. Змінити ключ елементу")
    print("  6. Вставити новий елемент")
    print("  7. Показати поточну чергу")
    print("  0. Вихід")
    print("-" * 48)

def main():
    """
    Головна функція: меню для роботи з чергою з пріоритетами.
    Підтримує два режими: max-heap та min-heap.
    """
    arr  = []       # поточна черга (зберігається як піраміда)
    mode = "max"    # поточний режим: "max" або "min"

    while True:
        show_menu(mode)
        choice = input("  Ваш вибір: ").strip()


        if choice == "1":
            print(f"\n  [Введення масиву → будуємо {mode.upper()}-heap]")
            arr = input_array()
            if mode == "max":
                build_max_heap(arr)
            else:
                build_min_heap(arr)
            print_array(arr, "Черга після побудови")

        # --- 2. Переключити режим ---
        elif choice == "2":
            if not arr:
                mode = "min" if mode == "max" else "max"
                print(f"\n  Режим змінено на {mode.upper()}")
                continue
            mode = "min" if mode == "max" else "max"
            # Перебудовуємо heap для нового режиму
            if mode == "max":
                build_max_heap(arr)
            else:
                build_min_heap(arr)
            print(f"\n  Режим змінено на {mode.upper()}, черга перебудована.")
            print_array(arr, "Черга")

        # --- 3. Переглянути max/min (HeapMax / HeapMin) ---
        elif choice == "3":
            if not arr:
                print("\n  [!] Черга порожня.")
                continue
            try:
                val = heap_max(arr) if mode == "max" else heap_min(arr)
                label = "Максимум" if mode == "max" else "Мінімум"
                print(f"\n  {label} черги: {val}  (корінь, не видалено)")
                print_array(arr, "Черга")
            except IndexError as e:
                print(f"\n  [!] {e}")

        # --- 4. Витягти max/min (HeapExtractMax / HeapExtractMin) ---
        elif choice == "4":
            if not arr:
                print("\n  [!] Черга порожня.")
                continue
            try:
                val = heap_extract_max(arr) if mode == "max" else heap_extract_min(arr)
                label = "Максимум" if mode == "max" else "Мінімум"
                print(f"\n  Витягнутий {label}: {val}")
                print_array(arr, "Черга після видалення")
            except IndexError as e:
                print(f"\n  [!] {e}")

        # --- 5. Змінити ключ (HeapIncreaseKey / HeapDecreaseKey) ---
        elif choice == "5":
            if not arr:
                print("\n  [!] Черга порожня.")
                continue
            print_array(arr, "Поточна черга")
            try:
                i = int(input(f"  Індекс елементу (0..{len(arr)-1}): "))
                if i < 0 or i >= len(arr):
                    print("  [!] Індекс за межами черги.")
                    continue
                new_key = int(input(f"  Новий ключ (зараз A[{i}]={arr[i]}): "))
                old_val = arr[i]
                if mode == "max":
                    heap_increase_key(arr, i, new_key)
                    print(f"\n  A[{i}] змінено: {old_val} → {new_key}")
                else:
                    heap_decrease_key(arr, i, new_key)
                    print(f"\n  A[{i}] змінено: {old_val} → {new_key}")
                print_array(arr, "Черга після зміни")
            except ValueError as e:
                print(f"\n  [!] {e}")

        # --- 6. Вставити новий елемент (MaxHeapInsert / MinHeapInsert) ---
        elif choice == "6":
            try:
                key = int(input("  Введіть ключ нового елементу: "))
                if mode == "max":
                    max_heap_insert(arr, key)
                else:
                    min_heap_insert(arr, key)
                print(f"\n  Вставлено: {key}")
                print_array(arr, "Черга після вставки")
            except ValueError as e:
                print(f"\n  [!] {e}")

        # --- 7. Показати чергу ---
        elif choice == "7":
            if not arr:
                print("\n  [!] Черга порожня.")
            else:
                print_array(arr, "Поточна черга")
                label = "Максимум" if mode == "max" else "Мінімум"
                print(f"  {label} (корінь): {arr[0]}")
                print(f"  Розмір черги:    {len(arr)}")

        # --- 0. Вихід ---
        elif choice == "0":
            print("\n  До побачення!\n")
            break

        else:
            print("\n  [!] Невідомий пункт. Введіть число від 0 до 7.")

if __name__ == "__main__":
    main()
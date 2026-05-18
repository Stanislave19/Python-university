import math

def hash_division(key: int, m: int) -> int:
    """Метод ділення: h(k) = k mod m"""
    return key % m


def hash_multiplication(key: int, m: int) -> int:
    """Метод множення: h(k) = floor(m * (k*A mod 1))
       A ≈ (√5 - 1) / 2  (золотий перетин)
    """
    A = (math.sqrt(5) - 1) / 2
    return math.floor(m * ((key * A) % 1))


#  ОПЕРАЦІЇ З ХЕШ-ТАБЛИЦЕЮ (МЕТОД ЛАНЦЮГІВ)
# Таблиця — список зі списків (bucket array).
# Кожен bucket — звичайний список Python (двозв'язний аналог).

def create_table(m: int) -> list:
    """Створити порожню хеш-таблицю розміром m."""
    return [[] for _ in range(m)]


def ChainedHashInsert(table: list, key: int, hash_func) -> None:
    """Вставити ключ у таблицю.
    Нові елементи додаються НА ПОЧАТОК ланцюга (O(1)).
    """
    m = len(table)
    slot = hash_func(key, m)
    if key in table[slot]:
        print(f"  [!] Ключ {key} вже існує у комірці {slot}.")
        return
    table[slot].insert(0, key)          # вставка на початок
    print(f"  Вставлено {key} → комірка {slot}")


def ChainedHashSearch(table: list, key: int, hash_func) -> bool:
    """Знайти ключ. Повертає True, якщо знайдено."""
    m = len(table)
    slot = hash_func(key, m)
    if key in table[slot]:
        pos = table[slot].index(key)
        print(f"  Знайдено {key} у комірці {slot}, позиція {pos} у ланцюгу.")
        return True
    print(f"  Ключ {key} НЕ знайдено (комірка {slot} не містить його).")
    return False


def ChainedHashDelete(table: list, key: int, hash_func) -> bool:
    """Видалити ключ. Повертає True, якщо видалено."""
    m = len(table)
    slot = hash_func(key, m)
    if key in table[slot]:
        table[slot].remove(key)
        print(f"  Видалено {key} з комірки {slot}.")
        return True
    print(f"  Ключ {key} НЕ знайдено — видалення неможливе.")
    return False


def ChainedHashShow(table: list) -> None:
    """Відобразити хеш-таблицю у вигляді ланцюгів."""
    m = len(table)
    print(f"\n{'─'*50}")
    print(f"  Хеш-таблиця (m = {m}, метод ланцюгів)")
    print(f"{'─'*50}")
    total = 0
    for i, bucket in enumerate(table):
        total += len(bucket)
        chain = " → ".join(str(k) for k in bucket) if bucket else "NULL"
        print(f"  T[{i:>3}]: {chain}")
    alpha = total / m if m else 0
    print(f"{'─'*50}")
    print(f"  Елементів: {total} | α = n/m = {alpha:.2f}")
    print(f"{'─'*50}\n")


HASH_FUNCS = {
    "1": ("Метод ділення  h(k)=k mod m",       hash_division),
    "2": ("Метод множення h(k)=⌊m·(kA mod 1)⌋", hash_multiplication),
}


def choose_hash_func() -> tuple:
    print("\n  Оберіть хеш-функцію:")
    for k, (name, _) in HASH_FUNCS.items():
        print(f"    {k}. {name}")
    ch = input("  Ваш вибір: ").strip()
    return HASH_FUNCS.get(ch, list(HASH_FUNCS.values())[0])


def get_int(prompt: str) -> int | None:
    try:
        return int(input(prompt))
    except ValueError:
        print("  [!] Введіть ціле число.")
        return None


def main():

    # --- Ініціалізація ---
    while True:
        m = get_int("  Введіть розмір таблиці m: ")
        if m and m > 0:
            break
        print("  [!] m повинно бути > 0.")

    table = create_table(m)
    func_name, hash_func = list(HASH_FUNCS.values())[0]
    print(f"  Активна хеш-функція: {func_name}")

    MENU = """
  1. Вставити ключ                 
  2. Знайти ключ                   
  3. Видалити ключ                 
  4. Показати таблицю             
  5. Змінити хеш-функцію           
  6. Скинути / нова таблиця        
  0. Вийти                         
  """

    while True:
        print(MENU)
        choice = input("  Ваш вибір: ").strip()

        if choice == "1":
            key = get_int("  Введіть ключ: ")
            if key is not None:
                ChainedHashInsert(table, key, hash_func)

        elif choice == "2":
            key = get_int("  Введіть ключ для пошуку: ")
            if key is not None:
                ChainedHashSearch(table, key, hash_func)

        elif choice == "3":
            key = get_int("  Введіть ключ для видалення: ")
            if key is not None:
                ChainedHashDelete(table, key, hash_func)

        elif choice == "4":
            ChainedHashShow(table)

        elif choice == "5":
            func_name, hash_func = choose_hash_func()
            print(f"  Активна хеш-функція: {func_name}")
            print("  [!] Зверніть увагу: зміна функції не переміщує вже вставлені ключі.")
            print("      Рекомендується скинути таблицю (пункт 6).")

        elif choice == "6":
            while True:
                m = get_int("  Новий розмір таблиці m: ")
                if m and m > 0:
                    break
            table = create_table(m)
            print(f"  Таблицю скинуто. m = {m}")

        elif choice == "0":
            print("  До побачення!")
            break

        else:
            print("  [!] Невідомий пункт меню.")

if __name__ == "__main__":
    main()
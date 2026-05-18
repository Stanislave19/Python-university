import math

_EMPTY   = None          # комірка порожня (ніколи не містила елемент)
_DELETED = "__DELETED__" # комірка звільнена після видалення

#  ХЕШ-ФУНКЦІЇ (ДОПОМІЖНІ)

def h_prime(key: int, m: int) -> int:
    """h'(k) = k mod m"""
    return key % m


def h2_double(key: int, m: int) -> int:
    """Друга функція для подвійного хешування: h₂(k) = 1 + (k mod (m-1))"""
    return 1 + (key % (m - 1))

#  ПОСЛІДОВНОСТІ ДОСЛІДЖЕНЬ

def probe_linear(key: int, i: int, m: int, **kwargs) -> int:
    """Лінійне дослідження: h(k,i) = (h'(k) + i) mod m"""
    return (h_prime(key, m) + i) % m


def probe_quadratic(key: int, i: int, m: int, c1: float = 0.5, c2: float = 0.5, **kwargs) -> int:
    """Квадратичне дослідження: h(k,i) = (h'(k) + c1*i + c2*i²) mod m"""
    return int(h_prime(key, m) + c1 * i + c2 * i * i) % m


def probe_double(key: int, i: int, m: int, **kwargs) -> int:
    """Подвійне хешування: h(k,i) = (h₁(k) + i*h₂(k)) mod m"""
    return (h_prime(key, m) + i * h2_double(key, m)) % m


#  ОПЕРАЦІЇ З ХЕШ-ТАБЛИЦЕЮ (ВІДКРИТА АДРЕСАЦІЯ)

def create_table(m: int) -> list:
    """Створити порожню хеш-таблицю розміром m."""
    return [_EMPTY] * m


def HashInsert(table: list, key: int, probe_func, **probe_kwargs) -> bool:
    """Вставити ключ у таблицю.
    Повертає True при успіху, False якщо таблиця повна або ключ вже є.
    """
    m = len(table)
    first_deleted = -1   # запам'ятовуємо першу DELETED-комірку

    for i in range(m):
        j = probe_func(key, i, m, **probe_kwargs)

        if table[j] is _EMPTY:
            # Порожня — вставляємо (або використовуємо першу DELETED)
            slot = first_deleted if first_deleted != -1 else j
            table[slot] = key
            print(f"  Вставлено {key} → комірка {slot} (кроків: {i+1})")
            return True

        elif table[j] == _DELETED:
            if first_deleted == -1:
                first_deleted = j   # запам'ятовуємо, але продовжуємо

        elif table[j] == key:
            print(f"  [!] Ключ {key} вже існує у таблиці (комірка {j}).")
            return False

    # Якщо вся таблиця — DELETED, але вільних немає
    if first_deleted != -1:
        table[first_deleted] = key
        print(f"  Вставлено {key} → комірка {first_deleted} (замість DELETED)")
        return True

    print(f"  [!] Таблиця переповнена! Вставка {key} неможлива.")
    return False


def HashSearch(table: list, key: int, probe_func, **probe_kwargs) -> int:
    """Знайти ключ. Повертає індекс або -1."""
    m = len(table)
    for i in range(m):
        j = probe_func(key, i, m, **probe_kwargs)

        if table[j] is _EMPTY:
            # Порожня комірка — ключ точно відсутній
            print(f"  Ключ {key} НЕ знайдено (кроків: {i+1}).")
            return -1

        elif table[j] == key:
            print(f"  Знайдено {key} у комірці {j} (кроків: {i+1}).")
            return j
        # _DELETED — пропускаємо, шукаємо далі

    print(f"  Ключ {key} НЕ знайдено (переглянуто всю таблицю).")
    return -1


def HashDelete(table: list, key: int, probe_func, **probe_kwargs) -> bool:
    """Видалити ключ. Позначає комірку як DELETED (не NULL!).
    Повертає True при успіху.
    """
    m = len(table)
    for i in range(m):
        j = probe_func(key, i, m, **probe_kwargs)

        if table[j] is _EMPTY:
            print(f"  Ключ {key} НЕ знайдено — видалення неможливе.")
            return False

        elif table[j] == key:
            table[j] = _DELETED
            print(f"  Видалено {key} з комірки {j} (позначено DELETED).")
            return True

    print(f"  Ключ {key} НЕ знайдено — видалення неможливе.")
    return False


def HashShow(table: list, probe_name: str = "") -> None:
    """Відобразити хеш-таблицю."""
    m = len(table)
    filled   = sum(1 for x in table if x is not _EMPTY and x != _DELETED)
    deleted  = sum(1 for x in table if x == _DELETED)
    alpha    = filled / m if m else 0

    print(f"\n{'─'*55}")
    print(f"  Хеш-таблиця (m={m}{', '+probe_name if probe_name else ''}, відкрита адресація)")
    print(f"{'─'*55}")

    # Друкуємо по дві колонки для компактності
    half = math.ceil(m / 2)
    for i in range(half):
        def cell_str(idx):
            if idx >= m:
                return ""
            v = table[idx]
            if v is _EMPTY:
                tag = "─────"
            elif v == _DELETED:
                tag = "DEL  "
            else:
                tag = f"{v:<5}"
            return f"  T[{idx:>3}]: {tag}"

        print(cell_str(i) + "   " + cell_str(i + half))

    print(f"{'─'*55}")
    print(f"  Заповнено: {filled} | DELETED: {deleted} | α = {alpha:.2f}")
    print(f"{'─'*55}\n")

#  КОНФІГУРАЦІЯ МЕТОДІВ ДОСЛІДЖЕННЯ

def build_probe_config(choice: str, m: int) -> tuple:
    """Повертає (назва, probe_func, probe_kwargs)"""
    if choice == "1":
        return "Лінійне дослідження", probe_linear, {}

    elif choice == "2":
        print("\n  Квадратичне дослідження: h(k,i)=(h'(k)+c1*i+c2*i²) mod m")
        print("  Для повного заповнення при простому m рекомендується c1=c2=0.5")
        try:
            c1 = float(input("  Введіть c1 [0.5]: ").strip() or "0.5")
            c2 = float(input("  Введіть c2 [0.5]: ").strip() or "0.5")
        except ValueError:
            c1, c2 = 0.5, 0.5
        return f"Квадратичне (c1={c1}, c2={c2})", probe_quadratic, {"c1": c1, "c2": c2}

    elif choice == "3":
        if m < 3:
            print("  [!] Для подвійного хешування потрібно m ≥ 3.")
        print(f"\n  Подвійне хешування:")
        print(f"    h1(k) = k mod {m}")
        print(f"    h2(k) = 1 + (k mod {m-1})")
        return "Подвійне хешування", probe_double, {}

    else:
        print("  Невідомий вибір, використовую лінійне.")
        return "Лінійне дослідження", probe_linear, {}


#  МЕНЮ

def get_int(prompt: str):
    try:
        return int(input(prompt))
    except ValueError:
        print("  [!] Введіть ціле число.")
        return None


PROBE_MENU = """
   Оберіть метод дослідження:           
   1. Лінійне                           
   2. Квадратичне                       
   3. Подвійне хешування                
 """

OPS_MENU = """
   1. Вставити ключ                     
   2. Знайти ключ                       
   3. Видалити ключ                     
   4. Показати таблицю                  
   5. Змінити метод дослідження         
   6. Скинути / нова таблиця            
   0. Вийти                             
 """


def init_table() -> tuple:
    """Ввести розмір, обрати метод — повертає (m, table, name, func, kwargs)"""
    while True:
        m = get_int("  Введіть розмір таблиці m (рекомендується просте число): ")
        if m and m > 0:
            break
        print("  [!] m повинно бути > 0.")

    table = create_table(m)

    print(PROBE_MENU)
    choice = input("  Ваш вибір: ").strip()
    name, func, kwargs = build_probe_config(choice, m)
    print(f"  Активний метод: {name}")
    return m, table, name, func, kwargs


def main():
    m, table, probe_name, probe_func, probe_kwargs = init_table()

    while True:
        print(OPS_MENU)
        choice = input("  Ваш вибір: ").strip()

        if choice == "1":
            key = get_int("  Введіть ключ: ")
            if key is not None:
                HashInsert(table, key, probe_func, **probe_kwargs)

        elif choice == "2":
            key = get_int("  Введіть ключ для пошуку: ")
            if key is not None:
                HashSearch(table, key, probe_func, **probe_kwargs)

        elif choice == "3":
            key = get_int("  Введіть ключ для видалення: ")
            if key is not None:
                HashDelete(table, key, probe_func, **probe_kwargs)

        elif choice == "4":
            HashShow(table, probe_name)

        elif choice == "5":
            print(PROBE_MENU)
            ch = input("  Ваш вибір: ").strip()
            probe_name, probe_func, probe_kwargs = build_probe_config(ch, m)
            print(f"  Активний метод: {probe_name}")
            print("  [!] Вже вставлені ключі залишаються на місці.")
            print("      Рекомендується скинути таблицю (пункт 6).")

        elif choice == "6":
            m, table, probe_name, probe_func, probe_kwargs = init_table()
            print(f"  Таблицю скинуто. m={m}, метод: {probe_name}")

        elif choice == "0":
            print("  До побачення!")
            break

        else:
            print("  [!] Невідомий пункт меню.")

if __name__ == "__main__":
    main()
class Node:
    def __init__(self, key):
        self.key    = key   # інформаційне поле
        self.parent = None  # батьківський вузол
        self.left   = None  # лівий син
        self.right  = None  # правий син

def _build(keys: list, lo: int, hi: int, parent):
    if lo > hi:
        return None

    mid        = (lo + hi) // 2
    node       = Node(keys[mid])
    node.parent = parent

    node.left  = _build(keys, lo,      mid - 1, node)
    node.right = _build(keys, mid + 1, hi,      node)

    return node

def create_tree(keys: list):
    if not keys:
        return None
    sorted_keys = sorted(keys)
    return _build(sorted_keys, 0, len(sorted_keys) - 1, None)

def show_tree(node, level: int = 0):
    if node is None:
        return
    show_tree(node.right, level + 1)
    print("    " * level + f"[{node.key}]")
    show_tree(node.left,  level + 1)

def pre_order(node, result=None):
    """
    корінь → ліве →  праве.
    """
    if result is None:
        result = []
    if node is not None:
        result.append(node.key)
        pre_order(node.left,  result)
        pre_order(node.right, result)
    return result


def in_order(node, result=None):
    """
    ліве → корінь → праве.
    """
    if result is None:
        result = []
    if node is not None:
        in_order(node.left,  result)
        result.append(node.key)
        in_order(node.right, result)
    return result


def post_order(node, result=None):
    """
    ліве → праве → корінь.
    """
    if result is None:
        result = []
    if node is not None:
        post_order(node.left,  result)
        post_order(node.right, result)
        result.append(node.key)
    return result

def validate_int_list(raw: str) -> list:
    raw   = raw.replace(",", " ")
    parts = raw.split()
    if not parts:
        raise ValueError("Список не може бути порожнім.")
    result = []
    for p in parts:
        try:
            result.append(int(p))
        except ValueError:
            raise ValueError(f"'{p}' не є цілим числом.")
    return result

def main():
    root = None

    while True:
        print("1. Створити дерево")
        print("2. Відобразити дерево")
        print("3. PreOrder  (прямий порядок)")
        print("4. PostOrder (зворотний порядок)")
        print("5. InOrder   (внутрішній порядок)")
        print("0. Вихід")

        choice = input("Оберіть дію: ").strip()

        if choice == "1":
            raw = input("Введіть ключі через пробіл (напр. 50 30 70 20 40 60 80): ")
            try:
                keys = validate_int_list(raw)
            except ValueError as e:
                print(f"  [!] Помилка: {e}")
                continue
            root = create_tree(keys)
            print(f"  [ok] Дерево створено з {len(keys)} вузлів.")
            print("  Вигляд дерева:")
            show_tree(root)

        elif choice == "2":
            if root is None:
                print("  [!] Дерево порожнє. Спочатку оберіть пункт 1.")
            else:
                show_tree(root)

        elif choice == "3":
            if root is None:
                print("  [!] Дерево порожнє.")
            else:
                print("  PreOrder:", pre_order(root))

        elif choice == "4":
            if root is None:
                print("  [!] Дерево порожнє.")
            else:
                print("  PostOrder:", post_order(root))

        elif choice == "5":
            if root is None:
                print("  [!] Дерево порожнє.")
            else:
                print("  InOrder:", in_order(root))

        elif choice == "0":
            print("До побачення!")
            break
        else:
            print("  [!] Невідома команда.")

if __name__ == "__main__":
    main()

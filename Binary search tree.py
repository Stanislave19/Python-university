class Node:
    def __init__(self, key):
        self.key    = key
        self.parent = None
        self.left   = None
        self.right  = None

def show_tree(node, level=0):
    if node is None:
        return
    show_tree(node.right, level + 1)
    print("    " * level + f"[{node.key}]")
    show_tree(node.left,  level + 1)

def search(root, key):
    node = root
    while node is not None:
        if   key == node.key: return node
        elif key <  node.key: node = node.left
        else:                 node = node.right
    return None

def minimum(node):
    while node.left is not None:
        node = node.left
    return node

def maximum(node):
    while node.right is not None:
        node = node.right
    return node

def successor(node):
    # А) є праве піддерево → мінімум правого
    if node.right is not None:
        return minimum(node.right)
    # Б) немає → піднімаємось угору поки йдемо з правого сина
    p = node.parent
    while p is not None and node == p.right:
        node, p = p, p.parent
    return p

def predecessor(node):
    # А) є ліве піддерево → максимум лівого
    if node.left is not None:
        return maximum(node.left)
    # Б) немає → піднімаємось угору поки йдемо з лівого сина
    p = node.parent
    while p is not None and node == p.left:
        node, p = p, p.parent
    return p

def insert(root, key):
    if search(root, key) is not None:
        print(f"  [!] {key} вже існує.")
        return root

    new = Node(key)
    if root is None:
        return new

    node = root
    while True:
        if key < node.key:
            if node.left is None:
                node.left, new.parent = new, node
                break
            node = node.left
        else:
            if node.right is None:
                node.right, new.parent = new, node
                break
            node = node.right
    return root

def _transplant(root, u, v):
    if   u.parent is None:   root = v
    elif u == u.parent.left: u.parent.left  = v
    else:                    u.parent.right = v
    if v is not None:
        v.parent = u.parent
    return root

def delete(root, key):
    node = search(root, key)
    if node is None:
        print(f"  [!] {key} не знайдено.")
        return root

    if node.left is None:
        # випадок 1 (листок) або 2 (один правий син)
        root = _transplant(root, node, node.right)

    elif node.right is None:
        # випадок 2 (один лівий син)
        root = _transplant(root, node, node.left)

    else:
        # випадок 3: два сини
        # знаходимо successor і фізично ставимо його на місце node
        succ = minimum(node.right)
        if succ.parent != node:
            root              = _transplant(root, succ, succ.right)
            succ.right        = node.right
            succ.right.parent = succ
        root             = _transplant(root, node, succ)
        succ.left        = node.left
        succ.left.parent = succ

    print(f"  [-] {key} видалено.")
    return root

def read_int(prompt):
    try:
        return int(input(prompt).strip())
    except ValueError:
        print("  [!] Введіть ціле число.")
        return None

def display(root):
    if root is None:
        print("  Дерево порожнє.")
    else:
        show_tree(root)


def main():
    root = None

    while True:
        print("1. Створити корінь")
        print("2. Вставити вузол")
        print("3. Пошук вузла")
        print("4. Видалити вузол")
        print("5. Мінімум")
        print("6. Максимум")
        print("7. Successor")
        print("8. Predecessor")
        print("9. Показати дерево")
        print("0. Вихід")

        choice = input("Оберіть дію: ").strip()

        if choice == "0":
            break

        if choice != "1" and root is None:
            print("  [!] Дерево порожнє. Спочатку створіть корінь (пункт 1).")
            continue

        if choice == "1":
            if root is not None:
                print("  [!] Корінь вже існує.")
            else:
                key = read_int("Ключ кореня: ")
                if key is not None:
                    root = Node(key)
                    print(f"  [+] Корінь {key} створено.")
                    display(root)

        elif choice == "2":
            key = read_int("Ключ: ")
            if key is not None:
                root = insert(root, key)
                display(root)

        elif choice == "3":
            key = read_int("Ключ: ")
            if key is not None:
                node = search(root, key)
                print(f"  {'Знайдено' if node else 'Не знайдено'}: {key}")

        elif choice == "4":
            key = read_int("Ключ: ")
            if key is not None:
                root = delete(root, key)
                display(root)

        elif choice == "5":
            print(f"  Мінімум: {minimum(root).key}")

        elif choice == "6":
            print(f"  Максимум: {maximum(root).key}")

        elif choice == "7":
            key = read_int("Ключ: ")
            if key is not None:
                node = search(root, key)
                if node is None:
                    print(f"  [!] {key} не знайдено.")
                else:
                    s = successor(node)
                    print(f"  Successor({key}) = {s.key if s else 'немає (максимальний)'}")

        elif choice == "8":
            key = read_int("Ключ: ")
            if key is not None:
                node = search(root, key)
                if node is None:
                    print(f"  [!] {key} не знайдено.")
                else:
                    p = predecessor(node)
                    print(f"  Predecessor({key}) = {p.key if p else 'немає (мінімальний)'}")

        elif choice == "9":
            display(root)

        else:
            print("  [!] Невідома команда.")

if __name__ == "__main__":
    main()
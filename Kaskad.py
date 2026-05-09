# Побудова мінімального каркасу алгоритмом Краскала з використанням DSU.

# Граф задається списком ребер.
# Кожне ребро — список [v1, v2, weight].


# --- DSU (Disjoint Set Union) ---
# parent — глобальний список, parent[v] = батько вершини v.
# Корінь множини вказує на самого себе: parent[v] == v.

parent = []

def set_make(v):
    parent[v] = v

def set_find(v):
    if parent[v] != v:
        parent[v] = set_find(parent[v])
    return parent[v]

def set_union(v1, v2):
    r1 = set_find(v1)
    r2 = set_find(v2)
    if r1 != r2:
        parent[r1] = r2
        return True
    return False


# --- Сортування вставками ---
# Для кожного елемента i зсуваємо його вліво
# доки попередній елемент має більшу вагу.

def sort(edges):
    for i in range(1, len(edges)):
        key = edges[i]
        j = i - 1
        while j >= 0 and edges[j][2] > key[2]:
            edges[j + 1] = edges[j]
            j -= 1
        edges[j + 1] = key


# --- Алгоритм Краскала ---
# 1. Сортуємо ребра за зростанням ваги.
# 2. Кожну вершину заносимо в окрему множину DSU.
# 3. Для кожного ребра:
#    - кінці в різних множинах → не утворює цикл → додаємо в каркас.
#    - кінці в одній множині → утворює цикл → пропускаємо.
# 4. Зупиняємось коли в каркасі рівно n-1 ребро.

def kruskal(n, edges):
    global parent
    parent = [0] * n

    sort(edges)

    for v in range(n):
        set_make(v)

    spanning_tree = []
    total_weight = 0

    print("\nПротокол алгоритму Краскала:")
    print(f"  {'Ребро':<10} {'Вага':>5}  Дія")
    print("  " + "-" * 38)

    for e in edges:
        v1, v2, w = e[0], e[1], e[2]
        if set_union(v1, v2):
            spanning_tree.append(e)
            total_weight += w
            print(f"  ({v1+1},{v2+1}){'':<6} {w:>5}  додано в каркас")
        else:
            print(f"  ({v1+1},{v2+1}){'':<6} {w:>5}  пропущено (цикл)")

        if len(spanning_tree) == n - 1:
            break

    return spanning_tree, total_weight


# --- Введення графа ---
# Варіант А: ввід з консолі (рядок за рядком)
def input_graph_console():
    print("=== Введення графа ===")
    n = int(input("Кількість вершин: "))
    m = int(input("Кількість ребер: "))
    print("Вводьте ребра у форматі: v1 v2 вага  (вершини нумеруються з 1)")
    edges = []
    for i in range(m):
        parts = input(f"  Ребро {i+1}: ").split()
        v1, v2, w = int(parts[0]) - 1, int(parts[1]) - 1, int(parts[2])
        edges.append([v1, v2, w])
    return n, edges

# Варіант Б: ввід одним рядком через пробіл
# Формат: спочатку n і m, потім всі ребра підряд через пробіл
# Приклад: "9 14  1 2 4  1 8 8  2 3 8 ..."
def input_graph_oneline():
    print("=== Введення графа ===")
    print("Введіть n і m через пробіл:")
    n, m = map(int, input().split())
    print(f"Введіть {m} ребер підряд (v1 v2 вага v1 v2 вага ...):")
    nums = list(map(int, input().split()))
    edges = []
    for i in range(m):
        v1 = nums[i * 3]     - 1
        v2 = nums[i * 3 + 1] - 1
        w  = nums[i * 3 + 2]
        edges.append([v1, v2, w])
    return n, edges

# Варіант В: граф прямо в коді (для тестування / демонстрації)
def input_graph_hardcoded():
    n = 9
    edges = [
        [0, 1, 4],
        [0, 7, 8],
        [1, 2, 8],
        [1, 7, 11],
        [2, 3, 7],
        [2, 5, 4],
        [2, 8, 2],
        [3, 4, 9],
        [3, 5, 14],
        [4, 5, 10],
        [5, 6, 2],
        [6, 7, 1],
        [6, 8, 6],
        [7, 8, 7],
    ]
    return n, edges


if __name__ == "__main__":
    print("Оберіть спосіб введення:")
    print("  1 — рядок за рядком")
    print("  2 — всі ребра одним рядком")
    print("  3 — тестовий граф з методички")
    choice = input("Ваш вибір: ").strip()

    if choice == "1":
        n, edges = input_graph_console()
    elif choice == "2":
        n, edges = input_graph_oneline()
    else:
        n, edges = input_graph_hardcoded()
        print(f"Граф з методички: {n} вершин, {len(edges)} ребер")

    tree, weight = kruskal(n, edges)

    print("\n=== Мінімальний каркас (алгоритм Краскала) ===")
    for e in tree:
        print(f"  ребро ({e[0]+1}, {e[1]+1})  вага = {e[2]}")
    print(f"\nЗагальна вага каркасу: {weight}")
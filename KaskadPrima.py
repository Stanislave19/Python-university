# --- Алгоритм Прима ---
# Допоміжні масиви (індекс = вершина 0..n-1):
#   visited[v] — True якщо v вже в каркасі
#   min_e[v]   — мінімальна вага ребра що з'єднує v з каркасом
#   sel_e[v]   — вершина каркасу з якою v з'єднана цим ребром
#
# Ініціалізація після вибору стартової вершини:
#   visited[start] = True
#   min_e[v] = вага(start, v) для всіх сусідів start, решта INF
#   sel_e[v] = start для всіх сусідів start
#
# Кожна ітерація (n-1 разів):
#   1. Серед невідвіданих знаходимо v з мінімальним min_e[v].
#   2. Позначаємо v відвіданою, ребро (sel_e[v], v) — в каркас.
#   3. Для кожного сусіда u вершини v:
#      якщо u не відвідана і вага(v,u) < min_e[u] — оновлюємо.

INF = float('inf')

def prim(n, adj, start):
    visited = [False] * n
    min_e   = [INF]   * n
    sel_e   = [-1]    * n

    visited[start] = True
    for v in range(n):
        if adj[start][v] != 0:
            min_e[v] = adj[start][v]
            sel_e[v] = start

    spanning_tree = []
    total_weight  = 0

    print(f"\nПротокол алгоритму Прима (старт: вершина {start+1}):")
    print(f"  {'Множина U':<36} {'Ребро':<10} {'Вага':>5}")
    print("  " + "-" * 55)

    u_set = [start + 1]
    u_str = "{" + ", ".join(map(str, u_set)) + "}"
    print(f"  {u_str:<36} {'—':<10} {'—':>5}")

    for _ in range(n - 1):
        best_v = -1
        for v in range(n):
            if not visited[v] and min_e[v] < INF:
                if best_v == -1 or min_e[v] < min_e[best_v]:
                    best_v = v

        if best_v == -1:
            break

        visited[best_v] = True
        u = sel_e[best_v]
        w = min_e[best_v]
        spanning_tree.append([u, best_v, w])
        total_weight += w

        u_set.append(best_v + 1)
        u_str = "{" + ", ".join(map(str, sorted(u_set))) + "}"
        print(f"  {u_str:<36} ({u+1},{best_v+1}){'':<5} {w:>5}")

        for v in range(n):
            if not visited[v] and adj[best_v][v] != 0:
                if adj[best_v][v] < min_e[v]:
                    min_e[v] = adj[best_v][v]
                    sel_e[v] = best_v

    return spanning_tree, total_weight


def input_graph():
    print("=== Введення графа ===")
    n = int(input("Кількість вершин: "))
    m = int(input("Кількість ребер: "))
    print("Вводьте ребра у форматі: v1 v2 вага  (вершини нумеруються з 1)")

    adj = [[0] * n for _ in range(n)]

    for i in range(m):
        parts = input(f"  Ребро {i+1}: ").split()
        v1, v2, w = int(parts[0]) - 1, int(parts[1]) - 1, int(parts[2])
        adj[v1][v2] = w
        adj[v2][v1] = w

    start = int(input("Початкова вершина: ")) - 1
    return n, adj, start


if __name__ == "__main__":
    n, adj, start = input_graph()
    tree, weight = prim(n, adj, start)

    print("\n=== Мінімальний каркас (алгоритм Прима) ===")
    for e in tree:
        print(f"  ребро ({e[0]+1}, {e[1]+1})  вага = {e[2]}")
    print(f"\nЗагальна вага каркасу: {weight}")
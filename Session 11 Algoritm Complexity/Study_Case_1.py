def knapsack_01(items, budget):
    n = len(items)
    # Inisialisasi tabel DP berukuran (n+1) x (budget+1)
    dp = [[0 for _ in range(budget + 1)] for _ in range(n + 1)]

    # Mengisi tabel DP (bottom-up)
    for i in range(1, n + 1):
        name, cost, benefit = items[i - 1]
        for w in range(budget + 1):
            if cost <= w:
                dp[i][w] = max(dp[i - 1][w], dp[i - 1][w - cost] + benefit)
            else:
                dp[i][w] = dp[i - 1][w]

    # Backtracking untuk menentukan peralatan yang dipilih
    selected_items = []
    w = budget
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            name, cost, benefit = items[i - 1]
            selected_items.append((name, cost, benefit))
            w -= cost

    selected_items.reverse()
    return dp[n][budget], selected_items


if __name__ == "__main__":
    equipment = [
        ("Laptop", 6, 9),
        ("Projector", 4, 6),
        ("Router", 2, 4),
        ("Printer", 3, 5),
        ("Network Attached Storage (NAS)", 5, 8)
    ]
    budget = 10

    max_benefit, selected = knapsack_01(equipment, budget)
    print("=== CASE STUDY 1: 0/1 KNAPSACK (Budget Rp10 Juta) ===")
    print(f"Maximum Benefit Score : {max_benefit}")
    print("Selected Equipment    :")
    for name, cost, benefit in selected:
        print(f"  - {name} (Cost: Rp{cost} juta, Benefit: {benefit})")
def min_coin_change(coins, target):
    # Inisialisasi array dp dengan nilai infinity dan base case dp[0] = 0
    dp = [float('inf')] * (target + 1)
    dp[0] = 0
    coin_used = [-1] * (target + 1)

    # Pengisian tabel DP dari 1 hingga target
    for x in range(1, target + 1):
        for c in coins:
            if c <= x and dp[x - c] + 1 < dp[x]:
                dp[x] = dp[x - c] + 1
                coin_used[x] = c

    # Backtracking untuk menemukan kombinasi koin yang dipilih
    combination = []
    current = target
    while current > 0:
        c = coin_used[current]
        combination.append(c)
        current -= c

    return dp[target], combination, dp


if __name__ == "__main__":
    coins = [1, 3, 4]  # dalam ribuan rupiah (Rp1.000, Rp3.000, Rp4.000)
    target = 6         # Rp6.000

    min_coins, combo, dp_coins = min_coin_change(coins, target)
    print("=== CASE STUDY 2: MINIMUM COIN CHANGE (Rp6.000) ===")
    print(f"DP Table (0..6 ribu) : {dp_coins}")
    print(f"Minimum Coins Needed : {min_coins} coins")
    combo_rp = [f"Rp{c * 1000:,}" for c in combo]
    print(f"Selected Coins       : {', '.join(combo_rp)}")
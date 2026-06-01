items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350},
}


def greedy_algorithm(items, budget):
    """Choose food by calories per cost."""
    sorted_items = sorted(
        items.items(),
        key=lambda item: item[1]["calories"] / item[1]["cost"],
        reverse=True,
    )

    selected_items = []
    total_cost = 0
    total_calories = 0

    for name, data in sorted_items:
        if total_cost + data["cost"] <= budget:
            selected_items.append(name)
            total_cost += data["cost"]
            total_calories += data["calories"]

    return selected_items, total_cost, total_calories


def dynamic_programming(items, budget):
    """Choose optimal food set by DP."""
    names = list(items.keys())
    n = len(names)
    dp = [[0] * (budget + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        name = names[i - 1]
        cost = items[name]["cost"]
        calories = items[name]["calories"]

        for current_budget in range(budget + 1):
            if cost <= current_budget:
                dp[i][current_budget] = max(
                    dp[i - 1][current_budget],
                    dp[i - 1][current_budget - cost] + calories,
                )
            else:
                dp[i][current_budget] = dp[i - 1][current_budget]

    selected_items = []
    current_budget = budget

    for i in range(n, 0, -1):
        if dp[i][current_budget] != dp[i - 1][current_budget]:
            name = names[i - 1]
            selected_items.append(name)
            current_budget -= items[name]["cost"]

    selected_items.reverse()
    total_cost = sum(items[name]["cost"] for name in selected_items)
    total_calories = sum(items[name]["calories"] for name in selected_items)
    return selected_items, total_cost, total_calories


def main():
    budget = 100
    print("Budget:", budget)
    print("Greedy:", greedy_algorithm(items, budget))
    print("Dynamic programming:", dynamic_programming(items, budget))


if __name__ == "__main__":
    main()

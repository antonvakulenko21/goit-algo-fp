import random
import matplotlib.pyplot as plt


def simulate_dice_rolls(rolls=100000):
    """Simulate dice rolls."""
    counts = {number: 0 for number in range(2, 13)}

    for _ in range(rolls):
        first = random.randint(1, 6)
        second = random.randint(1, 6)
        counts[first + second] += 1

    probabilities = {number: counts[number] / rolls for number in counts}
    return counts, probabilities


def analytical_probabilities():
    """Return exact probabilities."""
    combinations = {
        2: 1, 3: 2, 4: 3, 5: 4, 6: 5, 7: 6,
        8: 5, 9: 4, 10: 3, 11: 2, 12: 1,
    }
    return {number: combinations[number] / 36 for number in combinations}


def draw_probabilities(monte_carlo, analytical):
    """Draw probability chart."""
    sums = list(monte_carlo.keys())
    mc_values = [monte_carlo[number] * 100 for number in sums]
    exact_values = [analytical[number] * 100 for number in sums]

    x = range(len(sums))
    plt.figure(figsize=(10, 6))
    plt.bar([i - 0.2 for i in x], mc_values, width=0.4, label="Monte Carlo")
    plt.bar([i + 0.2 for i in x], exact_values, width=0.4, label="Analytical")
    plt.xticks(list(x), sums)
    plt.xlabel("Sum")
    plt.ylabel("Probability, %")
    plt.title("Dice roll probabilities")
    plt.legend()
    plt.show()


def main():
    rolls = 100000
    counts, monte_carlo = simulate_dice_rolls(rolls)
    analytical = analytical_probabilities()

    print("| Sum | Monte Carlo | Analytical |")
    print("|---:|---:|---:|")
    for number in range(2, 13):
        print(f"| {number} | {monte_carlo[number] * 100:.2f}% | {analytical[number] * 100:.2f}% |")

    draw_probabilities(monte_carlo, analytical)


if __name__ == "__main__":
    main()

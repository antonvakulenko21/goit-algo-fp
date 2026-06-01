import math
import matplotlib.pyplot as plt


def draw_branch(x, y, length, angle, level):
    """Draw one branch recursively."""
    if level == 0:
        return

    x_end = x + length * math.cos(angle)
    y_end = y + length * math.sin(angle)

    plt.plot([x, x_end], [y, y_end])

    new_length = length * 0.7
    draw_branch(x_end, y_end, new_length, angle + math.pi / 4, level - 1)
    draw_branch(x_end, y_end, new_length, angle - math.pi / 4, level - 1)


def draw_pythagoras_tree(level):
    """Draw Pythagoras tree."""
    plt.figure(figsize=(8, 8))
    draw_branch(0, 0, 1, math.pi / 2, level)
    plt.axis("equal")
    plt.axis("off")
    plt.title(f"Pythagoras tree, level {level}")
    plt.show()


def main():
    level = int(input("Enter recursion level: "))
    draw_pythagoras_tree(level)


if __name__ == "__main__":
    main()

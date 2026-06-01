import uuid
from collections import deque
import networkx as nx
import matplotlib.pyplot as plt


class Node:
    """Tree node."""
    def __init__(self, key, color="#1296F0"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


def build_sample_tree():
    """Create sample tree."""
    root = Node(0)
    root.left = Node(4)
    root.right = Node(1)
    root.left.left = Node(5)
    root.left.right = Node(10)
    root.right.left = Node(3)
    root.right.right = Node(7)
    return root


def dfs(root):
    """Iterative DFS traversal."""
    result = []
    stack = [root]

    while stack:
        node = stack.pop()
        if node:
            result.append(node)
            stack.append(node.right)
            stack.append(node.left)
    return result


def bfs(root):
    """Iterative BFS traversal."""
    result = []
    queue = deque([root])

    while queue:
        node = queue.popleft()
        if node:
            result.append(node)
            queue.append(node.left)
            queue.append(node.right)
    return result


def generate_colors(count):
    """Generate colors from dark to light."""
    colors = []
    for i in range(count):
        value = 50 + int(180 * i / max(count - 1, 1))
        colors.append(f"#{value:02x}{value:02x}ff")
    return colors


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    """Add edges recursively for drawing only."""
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)

        if node.left:
            graph.add_edge(node.id, node.left.id)
            left_x = x - 1 / 2 ** layer
            pos[node.left.id] = (left_x, y - 1)
            add_edges(graph, node.left, pos, x=left_x, y=y - 1, layer=layer + 1)

        if node.right:
            graph.add_edge(node.id, node.right.id)
            right_x = x + 1 / 2 ** layer
            pos[node.right.id] = (right_x, y - 1)
            add_edges(graph, node.right, pos, x=right_x, y=y - 1, layer=layer + 1)
    return graph


def draw_tree(root, title):
    """Draw tree."""
    tree = nx.DiGraph()
    pos = {root.id: (0, 0)}
    tree = add_edges(tree, root, pos)

    colors = [node[1]["color"] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]["label"] for node in tree.nodes(data=True)}

    plt.figure(figsize=(8, 5))
    nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors)
    plt.title(title)
    plt.show()


def visualize_traversal(root, traversal_function, title):
    """Visualize traversal order."""
    order = traversal_function(root)
    colors = generate_colors(len(order))

    for node, color in zip(order, colors):
        node.color = color

    print(title, ":", [node.val for node in order])
    draw_tree(root, title)


def main():
    root = build_sample_tree()
    visualize_traversal(root, dfs, "DFS traversal")

    root = build_sample_tree()
    visualize_traversal(root, bfs, "BFS traversal")


if __name__ == "__main__":
    main()

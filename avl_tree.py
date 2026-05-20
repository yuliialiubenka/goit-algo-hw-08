"""Shared AVL tree helpers and a matplotlib/networkx visualizer."""

from dataclasses import dataclass
from typing import Optional

import matplotlib.pyplot as plt
import networkx as nx

MIN_HEIGHT = 0
INITIAL_NODE_HEIGHT = 1


@dataclass
class AVLNode:
    """AVL tree node."""

    key: int
    height: int = INITIAL_NODE_HEIGHT
    left: Optional[AVLNode] = None
    right: Optional[AVLNode] = None


def get_height(node: Optional[AVLNode]) -> int:
    """Return the height of a node or zero for `None`."""

    return node.height if node is not None else MIN_HEIGHT


def get_balance(node: Optional[AVLNode]) -> int:
    """Return the balance factor for a node."""

    if node is None:
        return 0

    return get_height(node.left) - get_height(node.right)


def left_rotate(z: AVLNode) -> AVLNode:
    """Rotate the subtree left and return the new root."""

    y = z.right

    if y is None:
        return z

    t2 = y.left
    y.left = z
    z.right = t2

    z.height = 1 + max(get_height(z.left), get_height(z.right))
    y.height = 1 + max(get_height(y.left), get_height(y.right))

    return y


def right_rotate(y: AVLNode) -> AVLNode:
    """Rotate the subtree right and return the new root."""

    x = y.left

    if x is None:
        return y

    t3 = x.right
    x.right = y
    y.left = t3

    y.height = 1 + max(get_height(y.left), get_height(y.right))
    x.height = 1 + max(get_height(x.left), get_height(x.right))

    return x


def insert(root: Optional[AVLNode], key: int) -> AVLNode:
    """Insert a key into the AVL tree and rebalance it."""

    if root is None:
        return AVLNode(key)

    if key < root.key:
        root.left = insert(root.left, key)
    elif key > root.key:
        root.right = insert(root.right, key)
    else:
        return root

    root.height = 1 + max(get_height(root.left), get_height(root.right))
    balance = get_balance(root)

    if balance > 1 and root.left is not None:
        if key < root.left.key:
            root = right_rotate(root)
        else:
            root.left = left_rotate(root.left)
            root = right_rotate(root)

    if balance < -1 and root.right is not None:
        if key > root.right.key:
            root = left_rotate(root)
        else:
            root.right = right_rotate(root.right)
            root = left_rotate(root)

    return root


def build_avl_tree(values: list[int]) -> Optional[AVLNode]:
    """Build an AVL tree from a list of integers."""

    root: Optional[AVLNode] = None

    for value in values:
        root = insert(root, value)
    return root


def visualize_tree(root: Optional[AVLNode]) -> None:
    """Render the AVL tree using matplotlib and networkx."""

    if root is None:
        raise ValueError("Tree is empty")

    graph = nx.DiGraph()
    positions: dict[int, tuple[float, float]] = {}

    def add_nodes(node: AVLNode, x: float, y: float, horizontal_gap: float) -> None:
        """Add a node and its children to the graph with explicit positions."""

        graph.add_node(id(node), label=str(node.key))
        positions[id(node)] = (x, y)

        if node.left is not None:
            graph.add_edge(id(node), id(node.left))
            add_nodes(node.left, x - horizontal_gap, y - 1.0, horizontal_gap / 1.8)

        if node.right is not None:
            graph.add_edge(id(node), id(node.right))
            add_nodes(node.right, x + horizontal_gap, y - 1.0, horizontal_gap / 1.8)

    add_nodes(root, 0.0, 0.0, 2.0)

    labels = nx.get_node_attributes(graph, "label")

    plt.figure(figsize=(10, 6), constrained_layout=True)
    nx.draw(
        graph,
        positions,
        labels=labels,
        with_labels=True,
        node_size=1800,
        node_color="#e8f0fe",
        edge_color="#5f6368",
        font_size=11,
        font_weight="bold",
    )
    plt.title("AVL Tree Visualization")
    plt.axis("off")
    plt.show()


def main() -> None:
    """Build a sample tree and show it in a plot window."""

    root = build_avl_tree([10, 20, 30, 25, 28, 27, -1])
    visualize_tree(root)


if __name__ == "__main__":
    main()

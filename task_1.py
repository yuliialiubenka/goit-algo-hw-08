"""Task 1: find the minimum value in an AVL tree."""

from __future__ import annotations

from typing import Optional

from avl_tree import AVLNode, build_avl_tree

EMPTY_TREE_ERROR = "Tree is empty: no minimum value available"


def find_min_avl(root: Optional[AVLNode]) -> int:
    """Return the minimum key in an AVL tree."""

    if root is None:
        raise ValueError(EMPTY_TREE_ERROR)

    current = root
    # The smallest key is stored in the left-most node.
    while current.left is not None:
        current = current.left

    return current.key


def main() -> None:
    """Run a short demonstration for task 1."""

    root = build_avl_tree([10, 20, 30, 25, 28, 27, -1])
    print("AVL tree minimum:", find_min_avl(root))


if __name__ == "__main__":
    main()

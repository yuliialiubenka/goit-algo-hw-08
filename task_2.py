"""Task 2: find the sum of all values in an AVL tree."""

from __future__ import annotations

from typing import Optional

from avl_tree import AVLNode, build_avl_tree


def sum_avl_values(root: Optional[AVLNode]) -> int:
    """Return the sum of all keys stored in an AVL tree."""

    if root is None:
        return 0

    return root.key + sum_avl_values(root.left) + sum_avl_values(root.right)


def main() -> None:
    """Run a short demonstration for task 2."""

    root = build_avl_tree([10, 20, 30, 25, 28, 27, -1])

    print("AVL tree sum:", sum_avl_values(root))


if __name__ == "__main__":
    main()

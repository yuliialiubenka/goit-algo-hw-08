# Homework: AVL trees and Heaps

This repository contains solutions for three homework tasks:

- `task_1.py` — find the minimum value in an AVL tree (uses `avl_tree.build_avl_tree`).
- `task_2.py` — compute the sum of all values in an AVL tree.
- `task_3.py` — find the minimum total cost to connect cables using a min-heap (greedy approach).
- `avl_tree.py` — a small AVL implementation and a visualization helper using `networkx` + `matplotlib`.

## Files and purpose

- `avl_tree.py`: AVL node, `insert`, `build_avl_tree` and `visualize_tree(root)` for plotting.
- `task_1.py`: exports `find_min_avl(root: Optional[AVLNode]) -> int` and includes a short demo in `main()`.
- `task_2.py`: exports `sum_avl_values(root: Optional[AVLNode]) -> int` and includes a short demo in `main()`.
- `task_3.py`: exports `min_connection_cost(cables: Iterable[int]) -> int` and includes a demo list.

## Quick start

On Windows prefer the Python launcher `py` to create the venv and run scripts.

1. Create a virtual environment:

```cmd
py -3 -m venv .venv
```

2. Activate it (choose the command matching your shell):

cmd.exe:

```cmd
.venv\Scripts\activate
```

PowerShell (if blocked, allow for the process):

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Git Bash:

```bash
source .venv/Scripts/activate
```

macOS / Linux / WSL:

```bash
source .venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run demos

After activation you can run the demo scripts directly:

```cmd
py -3 task_1.py    # prints AVL minimum
py -3 task_2.py    # prints AVL sum
py -3 task_3.py    # prints minimum connection cost
py -3 avl_tree.py  # opens a matplotlib window with the tree visualization
```

## Notes

- The visualization requires `matplotlib` and `networkx` (listed in `requirements.txt`).
- The `task_*.py` files are intentionally small: they implement only the functions requested by the assignment and include tiny demos.
- If you prefer no GUI, skip installing `matplotlib`/`networkx` — `task_1.py`, `task_2.py` and `task_3.py` will still work.

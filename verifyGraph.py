"""
Verify a path solution for the arrow maze.

This script is used only for testing: given a graph file and a plain
moves file, it simulates the moves on the grid and checks whether
the final position ends at the bullseye and all steps are legal.
"""

import sys
import re


def in_bounds(r, c, max_rows, max_cols):
    """
    Return True if (r, c) is a valid position inside the grid.
    """
    return 0 <= r < max_rows and 0 <= c < max_cols


def main():
    """
    Expected usage:
        python verifyGraph.py <graph_file> <solution_file>
    where:
        graph_file    = original maze file (e.g., tiny.txt)
        solution_file = plain text moves file, one token per line (e.g., 2S, 10SE)
    """
    if len(sys.argv) != 3:
        print("Usage: python verifyGraph.py <graph_file> <solution_file>")
        sys.exit(1)

    graph_file = sys.argv[1]
    solution_file = sys.argv[2]

    # Read the maze grid, skipping the first line that contains dimensions.
    with open(graph_file, encoding="utf-8") as f:
        next(f)
        grid = [line.split() for line in f]

    row_count = len(grid)
    col_count = len(grid[0]) if row_count > 0 else 0

    # Read all move tokens (e.g., "2S", "5SE").
    with open(solution_file, encoding="utf-8") as f:
        tokens = f.read().split()

    # Start in the top-left corner of the grid.
    row_idx, col_idx = 0, 0
    bullseye = "O"

    for token in tokens:
        # Split token into numeric distance and direction part.
        # Example: "10SE" -> ["", "10", "SE", ""]
        parts = re.split(r"(\d+)", token)

        # If the token does not look like <number><direction>, skip it.
        # This makes the script robust to accidental extra strings.
        if len(parts) < 3 or not parts[1].isdigit():
            continue

        distance = int(parts[1])
        directions = parts[2].upper()

        # Before applying the move, ensure our current position is valid.
        if not in_bounds(row_idx, col_idx, row_count, col_count):
            print("Path is INCORRECT. Current position out of graph bounds before move.")
            sys.exit(0)

        current = grid[row_idx][col_idx].upper()

        # For non-bullseye cells, check that the move direction matches
        # the arrow direction in the cell.
        if current != bullseye:
            _, arrow_dir = current.split("-")
            if arrow_dir != directions:
                print(arrow_dir)
                print("Path is INCORRECT. Invalid direction for current node.")
                sys.exit(0)

        # Apply the movement. For a composite direction like "NE",
        # the original script applies the full distance along "N" and
        # then the full distance along "E".
        for d in list(directions):
            if d == "N":
                row_idx -= distance
            elif d == "S":
                row_idx += distance
            elif d == "E":
                col_idx += distance
            elif d == "W":
                col_idx -= distance
            else:
                print("Path is INCORRECT. Unknown direction found.")
                sys.exit(0)

            # Check bounds after each directional component.
            if not in_bounds(row_idx, col_idx, row_count, col_count):
                print("Path is INCORRECT. Final position out of graph bounds.")
                sys.exit(0)

    # Final check after processing all moves.
    if not in_bounds(row_idx, col_idx, row_count, col_count):
        print("Path is INCORRECT. Final position out of graph bounds.")
        sys.exit(0)

    final_cell = grid[row_idx][col_idx].upper()

    if final_cell == bullseye:
        print("Path is CORRECT.")
    else:
        print("Path is INCORRECT.", final_cell)


if __name__ == "__main__":
    main()

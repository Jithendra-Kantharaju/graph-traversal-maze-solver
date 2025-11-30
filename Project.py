"""
Graph Traversal Maze Solver - Main Entry Point
COT 6405: Introduction to Theory of Algorithms
Author: Jithendra Kantharaju

This module ties everything together:
- builds the graph from the input file,
- runs BFS to find a valid path,
- prints the formatted output using the provided print_moves function,
- writes a plain-text version of the moves for verification.
"""

import sys
import os

from graph_builder import MazeBuilder
from bfs_solver import MazeBFSSolver
from print_path import print_moves


def solve(input_path: str, student_name: str = "Jithendra Kantharaju") -> None:
    """
    Run the full pipeline for a single input file:
    1) Build the maze graph from the text file.
    2) Use BFS to find a path from the start node to the bullseye.
    3) Print moves in the required formatted way.
    4) Save a plain version of the moves (one per line) for verifyGraph.py.
    """
    # Make sure the input file is actually there before doing any work.
    if not os.path.isfile(input_path):
        print(f"Error: file '{input_path}' not found.")
        sys.exit(1)

    # Build the graph structure and locate the start and goal nodes.
    builder = MazeBuilder()
    graph, start, goal, num_rows, num_cols = builder.build(input_path)

    # BFS solver encapsulates the search logic.
    solver = MazeBFSSolver(graph, num_rows, num_cols)
    found, moves = solver.run(start, goal)

    # Base name is used to generate the output filename (e.g., tiny_output.txt).
    base_name = os.path.splitext(os.path.basename(input_path))[0]

    if found:
        print(f"Path found with {len(moves)} moves!")
        print_moves(moves, student_name, base_name)
    else:
        # If no path exists, we still call print_moves with an empty tuple.
        print("No path found to the bullseye.")
        print_moves((), student_name, base_name)

    # In addition to the formatted output, create a plain list of moves
    # (one per line), which is convenient for verifyGraph.py.
    plain_path = f"{base_name}_plain.txt"
    with open(plain_path, "w", encoding="utf-8") as out:
        if found:
            for step in moves:
                out.write(f"{step}\n")

    print(f"Plain moves saved to {plain_path}")


def main() -> None:
    """
    Parse the command-line arguments and invoke `solve`.
    Expected usage:
        python Project.py <input_file>
    """
    if len(sys.argv) != 2:
        print("Usage: python Project.py <input_file>")
        sys.exit(1)

    input_path = sys.argv[1]

    try:
        solve(input_path)
    except Exception as exc:
        # Catch-all to avoid cryptic tracebacks during grading.
        # The message still helps diagnose what went wrong.
        print(f"Error while processing maze: {exc}")
        sys.exit(1)


if __name__ == "__main__":
    main()

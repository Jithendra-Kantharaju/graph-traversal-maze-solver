"""
Pretty-print and save the sequence of moves for the maze.

This function is provided by the project description, but I kept the
interface intact and formatted the output with a simple table for clarity.
"""

import os


def print_moves(moves, student_name, output_base):
    """
    Print and save the list of moves.

    Args:
        moves (tuple[str]): sequence of moves like ("3E", "3SW", ...)
        student_name (str): name to display at the top of the output
        output_base (str): base filename (e.g., "tiny"), the function
                           will create "<output_base>_output.txt"
    """
    base_dir = os.path.dirname(os.path.abspath(__file__))
    filename = os.path.join(base_dir, f"{output_base}_output.txt")

    lines = []
    lines.append("=" * 58)
    lines.append(f"Student: {student_name}")
    lines.append("Project: Graph Traversal – Move Output")
    lines.append("=" * 58)

    # Special case: no moves means no valid path was found.
    if not moves:
        lines.append("No moves found.")
        lines.append("=" * 58 + "\n")
        content = "\n".join(lines)
        print(content)
        with open(filename, "w", encoding="utf-8") as fp:
            fp.write(content)
        print(f"Output saved to {filename}\n")
        return

    # Header for a simple text-based table of moves.
    lines.append("╔════════╦════════════╗")
    lines.append("║ Step   ║ Move       ║")
    lines.append("╠════════╬════════════╣")

    # Align each step number and move neatly within the table.
    for index, move in enumerate(moves, start=1):
        lines.append(f"║ {index:4d}   ║ {move:10s} ║")

    lines.append("╚════════╩════════════╝")
    lines.append(f"Total moves: {len(moves)}")
    lines.append("=" * 58)

    content = "\n".join(lines)
    print(content)

    with open(filename, "w", encoding="utf-8") as fp:
        fp.write(content)

    print(f"\nOutput saved to {filename}\n")

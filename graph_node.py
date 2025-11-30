"""
Node type for the maze graph.

Each MazeNode represents a single cell in the grid, identified by
(row, col) and color ('R', 'B', or None for the bullseye).
"""

class MazeNode:
    def __init__(self, row, col, color, raw_value):
        """
        Args:
            row (int): row index in the grid
            col (int): column index in the grid
            color (str | None): 'R', 'B', or None for the bullseye
            raw_value (str): original cell string (e.g., 'R-N', 'B-SE', or 'O')
        """
        self.row = row
        self.col = col
        self.color = color
        self.raw_value = raw_value

    def __eq__(self, other):
        """
        Nodes are considered equal if their row, col, and color match.
        This is enough to uniquely identify a position/state in the maze.
        """
        if not isinstance(other, MazeNode):
            return False
        return (
            self.row == other.row
            and self.col == other.col
            and self.color == other.color
        )

    def __hash__(self):
        """
        Hash is based on (row, col, color) so that MazeNode can be used
        as a key in dictionaries and as elements in sets.
        """
        return hash((self.row, self.col, self.color))

    def __repr__(self):
        """
        Helpful string representation for debugging.
        """
        return f"MazeNode({self.row}, {self.col}, {self.color})"

    def is_goal(self):
        """
        Returns True if this node represents the bullseye cell.
        """
        return self.raw_value == "O"

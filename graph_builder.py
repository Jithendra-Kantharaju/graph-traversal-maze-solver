"""
Graph construction for the arrow maze.

This module reads the input file, turns each valid cell into a MazeNode,
and builds a directed graph whose edges represent legal moves according
to the arrow directions and color-alternation rule.
"""

from graph_node import MazeNode


class MazeBuilder:
    """
    Responsible for turning the raw text grid into a graph structure.

    Each non-bullseye cell is represented as a MazeNode. Edges go from
    one arrow cell to any opposite-colored arrow cell (or bullseye) that
    can be reached by moving straight along its arrow direction.
    """

    # Mapping from direction code to (row_delta, col_delta).
    # For example, "N" means move up one row, "SE" means move down-right.
    DIRECTIONS = {
        "N": (-1, 0),
        "S": (1, 0),
        "E": (0, 1),
        "W": (0, -1),
        "NE": (-1, 1),
        "NW": (-1, -1),
        "SE": (1, 1),
        "SW": (1, -1),
    }

    def build(self, path):
        """
        Read the grid from `path` and construct:
        - a dictionary mapping MazeNode -> list of outgoing edges
        - the start node (top-left arrow)
        - the goal node (bullseye in bottom-right)
        - row and column counts

        Returns:
            adjacency, start_node, goal_node, rows, cols
        """
        with open(path, "r", encoding="utf-8") as f:
            lines = f.readlines()

        # First line gives the grid dimensions.
        dims = lines[0].split()
        rows, cols = int(dims[0]), int(dims[1])

        # Read the remaining lines into a 2D list of tokens.
        grid = []
        for i in range(1, rows + 1):
            grid.append(lines[i].split())

        # Create MazeNode objects for every non-bullseye cell.
        # We key them by (row, col, color) so we can look them up easily.
        node_map = {}
        for r in range(rows):
            for c in range(cols):
                token = grid[r][c]
                if token != "O":
                    color = token[0]  # 'R' or 'B'
                    node_map[(r, c, color)] = MazeNode(r, c, color, token)

        # The bullseye is treated as a special node with color=None.
        bullseye = MazeNode(rows - 1, cols - 1, None, "O")

        # Initialize adjacency list: each node has a list of outgoing edges.
        # Each edge will be represented as (neighbor_node, direction_code, step_count).
        adjacency = {node: [] for node in node_map.values()}
        adjacency[bullseye] = []

        def lookup(rr, cc, color):
            """
            Small helper: get the MazeNode at (rr, cc, color),
            or None if it doesn't exist.
            """
            return node_map.get((rr, cc, color))

        # For each cell, add edges according to its arrow direction
        # and the alternating-color rule.
        for r in range(rows):
            for c in range(cols):
                token = grid[r][c]
                if token == "O":
                    # The bullseye itself has no outgoing edges.
                    continue

                color = token[0]
                # Direction code is everything after "R-" or "B-".
                direction_code = token[2:]
                if direction_code not in self.DIRECTIONS:
                    # Ignore any unexpected direction codes.
                    continue

                # Legal moves from this cell must end on the opposite color.
                opposite_color = "B" if color == "R" else "R"
                dr, dc = self.DIRECTIONS[direction_code]

                # Step along the ray, one step at a time, counting distance.
                step_count = 1
                nr, nc = r + dr, c + dc

                # Keep going until we leave the grid.
                while 0 <= nr < rows and 0 <= nc < cols:
                    target_token = grid[nr][nc]

                    # Case 1: bullseye. Always a valid target; stop scanning.
                    if target_token == "O":
                        source = lookup(r, c, color)
                        if source is not None:
                            adjacency[source].append((bullseye, direction_code, step_count))
                        break

                    # Case 2: opposite-colored arrow. Valid target, but we still
                    # continue scanning beyond it to capture other possible moves.
                    if target_token[0] == opposite_color:
                        source = lookup(r, c, color)
                        dest = lookup(nr, nc, opposite_color)
                        if source is not None and dest is not None:
                            adjacency[source].append((dest, direction_code, step_count))

                    # Move one more step along the direction.
                    step_count += 1
                    nr += dr
                    nc += dc

        # The starting node is the arrow at (0, 0), using its color.
        start_color = grid[0][0][0]
        start_node = lookup(0, 0, start_color)
        end_node = bullseye

        return adjacency, start_node, end_node, rows, cols

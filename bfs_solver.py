"""
Breadth-first search solver for the maze.

Given a graph of MazeNode objects and designated start and goal nodes,
this class runs BFS to find a path (if one exists) and returns the
sequence of moves in the format expected by print_moves.
"""

from collections import deque


class MazeBFSSolver:
    def __init__(self, graph, rows, cols):
        """
        Args:
            graph (dict): adjacency list mapping MazeNode -> list of edges
                          each edge is (neighbor_node, direction, steps)
            rows (int): number of rows in the grid (not strictly required,
                        but useful if we ever want additional checks)
            cols (int): number of columns in the grid
        """
        self.graph = graph
        self.rows = rows
        self.cols = cols

    def run(self, start_node, goal_node):
        """
        Perform BFS from start_node until goal_node (or any bullseye node)
        is reached.

        Returns:
            (found, moves_tuple)
            found (bool): True if a path was found
            moves_tuple (tuple[str]): sequence of moves, e.g. ("2S", "5SE", ...)
        """
        if start_node is None or goal_node is None:
            # Defensive check: no graph to search if start or goal is missing.
            return False, ()

        # Each queue element stores (current_node, path_so_far).
        queue = deque([(start_node, [])])
        visited = {start_node}

        while queue:
            current, path = queue.popleft()

            # Stop as soon as we reach the goal (or any bullseye).
            if current == goal_node or current.is_goal():
                return True, tuple(path)

            # Explore all neighbors reachable in a single move.
            for nxt, direction, steps in self.graph.get(current, []):
                if nxt not in visited:
                    visited.add(nxt)
                    # Append the new move to the path. The format "<steps><direction>"
                    # matches what verifyGraph.py expects.
                    updated = path + [f"{steps}{direction}"]
                    queue.append((nxt, updated))

        # If we exhaust the queue without reaching the goal, no path exists.
        return False, ()

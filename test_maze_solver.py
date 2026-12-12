import unittest
from maze_solver import bfs, dfs, generate_maze

SIMPLE = [
    "#######",
    "#S    #",
    "# ### #",
    "# #E  #",
    "#######",
]
NO_PATH = [
    "#####",
    "#S#E#",
    "#####",
]
OPEN = [
    "#####",
    "#S  #",
    "#  E#",
    "#####",
]


def valid(maze, path):
    return all(abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1 and maze[b[0]][b[1]] != "#"
               for a, b in zip(path, path[1:]))


class TestMaze(unittest.TestCase):
    def test_bfs_is_shortest(self):
        path, _ = bfs(OPEN)
        self.assertEqual(len(path) - 1, 3)

    def test_both_find_valid_path(self):
        for m in (SIMPLE, OPEN, generate_maze()):
            for algo in (bfs, dfs):
                path, _ = algo(m)
                self.assertIsNotNone(path)
                self.assertTrue(valid(m, path))

    def test_no_path(self):
        self.assertIsNone(bfs(NO_PATH)[0])
        self.assertIsNone(dfs(NO_PATH)[0])

    def test_bfs_not_longer_than_dfs(self):
        m = generate_maze()
        self.assertLessEqual(len(bfs(m)[0]), len(dfs(m)[0]))


if __name__ == "__main__":
    unittest.main()

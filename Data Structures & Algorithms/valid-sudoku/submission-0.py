class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # Approach: Verify using hash maps for rows, cols, and 3x3 grids
        # Can't group verify--must verify using one map for each row, col, grid
        # Solution would be O(1) b/c would run 9x9 row ops, 9x9 col ops, 9x9 grid
        # ops. So 81x3 total operations
        # Honestly seems pretty good to me! Let's get started.
        rows = {i:{} for i in range(9)}
        cols = {i:{} for i in range(9)}
        grids = {i:{} for i in range(9)}
        # Through rows: row-first traversal
        for i in range(9):
            row = rows[i]
            for j in range(9):
                entry = board[i][j]
                if entry == '.':
                    continue
                elif row.get(entry) is None:
                    row[entry] = True
                else:
                    return False
        # Through cols: col-first traversal
        for j in range(9):
            col = cols[j]
            for i in range(9):
                entry = board[i][j]
                if entry == '.':
                    continue
                elif col.get(entry) is None:
                    col[entry] = True
                else:
                    return False
        # Through grids: unique 3x3 traversal
        for y in range(3):
            for x in range(3):
                grid = grids[x + y * 3]
                # i decides which row. j decides which column
                i = y * 3; j = x * 3
                for m in range(3):
                    for n in range(3):
                        entry = board[i + m][j + n]
                        if entry == '.':
                            continue
                        elif grid.get(entry) is None:
                            grid[entry] = True
                        else:
                            return False
        return True

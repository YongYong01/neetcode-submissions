class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        for row in board:
            values = [x for x in row if x != "."]

            if len(values) != len(set(values)):
                return False

        for c in range(9):
            column = [row[c] for row in board if row[c] != "."]

            if len(column) != len(set(column)):
                return False

        for r in range(0, 9, 3):
            for c in range(0, 9, 3):
                box = [board[i][j]
                       for i in range(r, r + 3)
                       for j in range(c, c + 3)
                       if board[i][j] != "."]

                if len(box) != len(set(box)):
                    return False

        return True
class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        cond_one = True
        cond_two = True
        cond_three = True

        # Row-wise duplicate check
        for i in range(0, 9):
            freq = {}
            for j in range(0, 9):
                freq[board[i][j]] = freq.get(board[i][j], 0) + 1

            if "." in freq:
                del freq["."]
            for val in freq:
                if freq.get(val, 0) > 1:
                    cond_one = False

        # Column-wise duplicate check
        for j in range(0, 9):
            freq = {}
            for i in range(0, 9):
                freq[board[i][j]] = freq.get(board[i][j], 0) + 1

            if "." in freq:
                del freq["."]
            for val in freq:
                if freq.get(val, 0) > 1:
                    cond_two = False

        # 3x3 Grid-wise duplicate check
        for r in [0, 3, 6]:
            for c in [0, 3, 6]:
                freq = {}
                for i in range(r, r + 3):
                    for j in range(c, c + 3):
                        freq[board[i][j]] = freq.get(board[i][j], 0) + 1

                if "." in freq:
                    del freq["."]
                for val in freq:
                    if freq.get(val, 0) > 1:
                        cond_three = False

        return cond_one and cond_two and cond_three
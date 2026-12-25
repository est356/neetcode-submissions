class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        ROWS, COLS = len(matrix), len(matrix[0])

        top, bot = 0, ROWS - 1
        while top <= bot:
            row = (top + bot) // 2
            if target > matrix[row][-1]:
                top = row + 1
            elif target < matrix[row][0]:
                bot = row - 1
            else:
                break
        if top > bot:
            return False
        l, r = 0, COLS - 1

        while l <= r:
            val = (l + r) // 2

            if matrix[row][val] == target:
                return True
            elif matrix[row][val] > target:
                r = val - 1
            else:
                l = val + 1
        return False
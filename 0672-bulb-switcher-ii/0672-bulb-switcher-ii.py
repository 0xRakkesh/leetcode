class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        # Only the first three bulbs and up to three presses affect the count.
        return ((1, 2, 2, 2), (1, 3, 4, 4), (1, 4, 7, 8))[min(n, 3) - 1][min(presses, 3)]
        
class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        i, j = 0, 0
        total = 0
        max_sum = float("-inf")

        while j < len(nums):
            total += nums[j]

            if j - i + 1 == k:
                max_sum = max(max_sum, total)
                total -= nums[i]
                i += 1

            j += 1

        return max_sum / k
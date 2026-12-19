class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        numbers = sorted((num, i) for i, num in enumerate(nums))

        left = 0
        right = len(numbers) - 1

        while left < right:
            total = numbers[left][0] + numbers[right][0]

            if total > target:
                right -= 1
            elif total < target:
                left += 1
            else:
                return [numbers[left][1], numbers[right][1]]
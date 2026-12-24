class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        i = 0
        for num in nums :
            comp = target - num
            if comp in seen :
                return [i,seen[comp]]
            seen[num] = i
            i += 1
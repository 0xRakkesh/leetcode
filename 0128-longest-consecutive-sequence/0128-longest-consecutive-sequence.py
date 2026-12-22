class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        arr = set(nums)
        res = 0
        for num in arr :
            if num-1 not in arr :
               length = 0 
               while (num + length) in arr :
                   length += 1
               res = max(length,res)   
        return res
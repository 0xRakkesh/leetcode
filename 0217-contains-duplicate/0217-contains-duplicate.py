class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        nums.sort()
        uniq = list(set(nums))
        uniq.sort()
        if uniq == nums :
            return False
        else :
            return True
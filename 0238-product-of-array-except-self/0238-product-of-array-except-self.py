class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        left=[]
        right=[]
        product = 1
        for i in range(len(nums)):
            product = product * nums[i]
            left.append(product)

        product = 1
        for i in range(len(nums)):
            product = product * nums[len(nums)-i-1]
            right.append(product)

        right.reverse()
        answer = []
        for i in range(len(nums)) :
            if i == 0:
               result = right[i+1]
            elif i == len(nums) - 1 :
               result = left[i-1]
            else:
               result = left[i-1] * right[i+1]

            answer.append(result)

        return answer

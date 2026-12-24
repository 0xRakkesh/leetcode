class Solution:
    def isPalindrome(self, s: str) -> bool:
        arr = []
        for a in s :
            if a.isalnum() :
               arr.append(a)

        s = ''.join(arr)
        s = s.lower()
        left = 0
        right = len(s)-1
        while left < right :
            if s[left] != s[right] :
               return False
            else :
                left += 1
                right -= 1
        return True 
                    
           
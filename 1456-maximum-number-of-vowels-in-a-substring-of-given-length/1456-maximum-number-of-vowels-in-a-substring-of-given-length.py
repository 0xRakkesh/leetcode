class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        i,j = 0,0
        vowel = 0
        maxvowel = 0

        while j < len(s):
           if s[j] in ('a','e','i','o','u'):
              vowel += 1
           if j-i+1 == k :
              maxvowel = max(maxvowel,vowel)
              if s[i] in ('a','e','i','o','u'):
                 vowel -= 1
              i += 1
           j +=1
        return maxvowel
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t) :
            return False
        ana = {}
        for i in range(len(s)) :
            ana[s[i]] = ana.get(s[i],0)+1
            ana[t[i]] = ana.get(t[i],0)-1
        for i in ana:
            if ana[i] != 0 :
               return False  
        return True
    

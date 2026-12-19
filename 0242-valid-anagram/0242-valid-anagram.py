class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        key1 = list(set(s))
        value1 = []
        for i in key1:
            value1.append(s.count(i))
        
        words1 = dict(zip(key1, value1))

        key2 = list(set(t))
        value2 = []
        for i in key2:
            value2.append(t.count(i))

        words2 = dict(zip(key2, value2))

        if words1 == words2:
           return True
        else:
           return False

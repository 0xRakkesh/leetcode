class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq = {}
        for i in nums:
            freq[i] = freq.get(i, 0) + 1

        freq = dict(sorted(freq.items(), key=lambda item: item[1], reverse=True))
        
        arr = []
        for i, (key, value) in enumerate(freq.items()):
            if i < k:
               arr.append(key)
            else:
               break
        return arr
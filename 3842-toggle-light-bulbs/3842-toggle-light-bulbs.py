class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        needON = set()
        for bulb in bulbs:
            if bulb in needON:
               needON.remove(bulb)
            else:
               needON.add(bulb)

        return sorted(list(needON))
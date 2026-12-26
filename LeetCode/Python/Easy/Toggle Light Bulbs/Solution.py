class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        freq = {}
        for i in bulbs:
            freq[i] = freq.get(i, 0) + 1
        
        res = []
        for i, j in freq.items():
            if j % 2 == 1:
                res.append(i)
        
        return sorted(res)
        

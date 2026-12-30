class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq = {}
        for i in arr:
            if i in arr:
                freq[i] = freq.get(i, 0) + 1

        l = []
        for keys, values in freq.items():
            if values == 1:
                l.append(keys)  
            
        if k <= len(l):
            return l[k - 1]
        else:
            return ""
        

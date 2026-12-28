class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)
        
        # Step 1: Record coverage intervals of existing bulbs
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1
        
        # Build visibility array using prefix sums
        visible = [False] * n
        active_lights = 0
        for i in range(n):
            active_lights += diff[i]
            if active_lights > 0:
                visible[i] = True
                
        # Step 2: Greedily place new bulbs (radius = 1)
        added_bulbs = 0
        i = 0
        while i < n:
            if not visible[i]:
                # Place a bulb at i + 1 to cover i, i + 1, and i + 2
                added_bulbs += 1
                i += 3
            else:
                i += 1
                
        return added_bulbs

class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        # We only ever need to care about at most the first 3 bulbs
        n = min(n, 3)
        
        # 0 presses leaves all bulbs in their initial ON state
        if presses == 0:
            return 1
        
        # With 1 bulb, it can either be ON or OFF (2 states)
        if n == 1:
            return 2
        
        # With 2 bulbs:
        # 1 press: (Button 1 -> both OFF), (Button 2 -> 1 ON, 2 OFF), (Button 3 -> 1 OFF, 2 ON). (3 states)
        # 2+ presses: All 4 combinations of ON/OFF are achievable. (4 states)
        if n == 2:
            return 3 if presses == 1 else 4
        
        # With 3 or more bulbs:
        # 1 press: Pressing each of the 4 buttons once yields 4 distinct states.
        if presses == 1:
            return 4
        # 2 presses: All 8 states EXCEPT the one produced by pressing Button 4 alone are reachable.
        if presses == 2:
            return 7
        # 3+ presses: All 2^3 = 8 possible states are reachable.
        return 8

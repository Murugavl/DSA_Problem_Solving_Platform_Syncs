from typing import List

class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n
        
        # left[i]: length of the longest arithmetic subarray ending at i
        left = [1] * n
        left[1] = 2
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
            else:
                left[i] = 2
                
        # right[i]: length of the longest arithmetic subarray starting at i
        right = [1] * n
        right[n - 2] = 2
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1
            else:
                right[i] = 2
                
        # Base answer: replacing the first or last element to extend by 1
        ans = max(max(left), right[1] + 1, left[n - 2] + 1)
        
        # Try replacing nums[i] for each interior index i
        for i in range(1, n - 1):
            # Option 1: Extend left or right side independently
            ans = max(ans, left[i - 1] + 1, right[i + 1] + 1)
            
            # Option 2: Bridge left and right sides if the gap is divisible by 2
            diff_span = nums[i + 1] - nums[i - 1]
            if diff_span % 2 == 0:
                d = diff_span // 2
                
                # Check how many elements on the left match the difference d
                if i >= 2 and nums[i - 1] - nums[i - 2] == d:
                    l_len = left[i - 1]
                else:
                    l_len = 1
                    
                # Check how many elements on the right match the difference d
                if i + 2 < n and nums[i + 2] - nums[i + 1] == d:
                    r_len = right[i + 1]
                else:
                    r_len = 1
                    
                ans = max(ans, l_len + 1 + r_len)
                
        return ans

class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        
        def sum_subarray_mins(arr: list[int]) -> int:
            total = 0
            stack = []  # Monotonic increasing stack storing indices
            
            # Iterate up to n (inclusive) to flush remaining elements using -inf
            for right in range(n + 1):
                curr = arr[right] if right < n else float('-inf')
                
                while stack and arr[stack[-1]] >= curr:
                    mid = stack.pop()
                    left = stack[-1] if stack else -1
                    total += arr[mid] * (mid - left) * (right - mid)
                    
                stack.append(right)
            return total

        # Trick: sum(max) of nums is equal to -sum(min) of -nums
        max_sum = -sum_subarray_mins([-x for x in nums])
        min_sum = sum_subarray_mins(nums)
        
        return max_sum - min_sum

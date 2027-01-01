# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        left, right = 1, n
        
        while left < right:
            mid = left + (right - left) // 2
            if isBadVersion(mid):
                # mid is bad, so the first bad version is mid or earlier
                right = mid
            else:
                # mid is good, so the first bad version must be after mid
                left = mid + 1
                
        return left

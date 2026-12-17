
class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        if n <= 3:
            return n

        ans = 2

        for i in range(n):
            for j in (i + 1, i + 2):
                if j >= n:
                    continue

                d = nums[j] - nums[j - 1]
                changes = 0
                prev = nums[i]

                for k in range(i + 1, n):
                    expected = prev + d

                    if nums[k] != expected:
                        changes += 1

                    if changes > 1:
                        break

                    prev = expected
                    ans = max(ans, k - i + 1)

        return ans

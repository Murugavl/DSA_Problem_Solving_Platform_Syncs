from collections import deque
from typing import List


class Solution:

  def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
    n = len(nums)

    # Build prefix sums
    P = [0] * (n + 1)
    C = [0] * (n + 1)
    for i in range(n):
      P[i + 1] = P[i] + nums[i]
      C[i + 1] = C[i] + cost[i]

    # Line representation: (slope m, intercept b)
    def eval_line(line, x):
      return line[0] * x + line[1]

    # Returns True if line2 is redundant between line1 and line3
    # (m1 > m2 > m3)
    def is_redundant(line1, line2, line3):
      m1, b1 = line1
      m2, b2 = line2
      m3, b3 = line3
      return (b2 - b1) * (m2 - m3) >= (b3 - b2) * (m1 - m2)

    dq = deque()
    # Base case for l = 0: dp[0] = 0, C[0] = 0 -> m = 0, b = 0
    dq.append((0, 0))

    dp = [0] * (n + 1)
    total_cost_sum = C[n]

    for r in range(1, n + 1):
      x = P[r]
      # Pop lines from the front that are no longer optimal for increasing x
      while len(dq) >= 2 and eval_line(dq[0], x) >= eval_line(dq[1], x):
        dq.popleft()

      best_val = eval_line(dq[0], x)
      dp[r] = P[r] * C[r] + k * total_cost_sum + best_val

      # Add new line for l = r
      new_line = (-C[r], dp[r] - k * C[r])
      while len(dq) >= 2 and is_redundant(dq[-2], dq[-1], new_line):
        dq.pop()
      dq.append(new_line)

    return dp[n]

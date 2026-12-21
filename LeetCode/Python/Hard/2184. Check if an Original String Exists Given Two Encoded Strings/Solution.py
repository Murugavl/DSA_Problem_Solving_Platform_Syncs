from functools import cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)

        def get_possible_lengths(s: str, idx: int) -> list[tuple[int, int]]:
            """Returns all possible (total_length, next_index) starting from a digit at idx."""
            res = []
            val = 0
            # Consecutive digits do not exceed 3
            for k in range(idx, min(idx + 3, len(s))):
                if s[k].isdigit():
                    val = val * 10 + int(s[k])
                    res.append((val, k + 1))
                else:
                    break
            return res

        @cache
        def dfs(i: int, j: int, diff: int) -> bool:
            # Base case: reached the end of both strings
            if i == n1 and j == n2:
                return diff == 0

            # 1. If s1[i] is a digit, expand all possible numeric values
            if i < n1 and s1[i].isdigit():
                for val, next_i in get_possible_lengths(s1, i):
                    if dfs(next_i, j, diff + val):
                        return True
                return False

            # 2. If s2[j] is a digit, expand all possible numeric values
            if j < n2 and s2[j].isdigit():
                for val, next_j in get_possible_lengths(s2, j):
                    if dfs(i, next_j, diff - val):
                        return True
                return False

            # 3. Both are either letters or at the end of their string
            if diff > 0:
                # s1 is ahead; s2 must consume a letter to reduce the gap
                return j < n2 and dfs(i, j + 1, diff - 1)
            elif diff < 0:
                # s2 is ahead; s1 must consume a letter to reduce the gap
                return i < n1 and dfs(i + 1, j, diff + 1)
            else:
                # diff == 0: Both must have matching letters
                return i < n1 and j < n2 and s1[i] == s2[j] and dfs(i + 1, j + 1, 0)

        return dfs(0, 0, 0)


class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:

        m = len(land)
        n = len(land[0])

        result = []

        for i in range(m):
            for j in range(n):

                if land[i][j] == 1:

                    r1, c1 = i, j

                    r2 = i
                    c2 = j

                    # Find bottom-right column
                    while c2 < n and land[r1][c2] == 1:
                        c2 += 1

                    # Find bottom-right row
                    while r2 < m and land[r2][c1] == 1:
                        r2 += 1

                    result.append([r1, c1, r2 - 1, c2 - 1])

                    # Mark farmland as visited
                    for x in range(r1, r2):
                        for y in range(c1, c2):
                            land[x][y] = 0

        return result

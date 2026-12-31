class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        count = {}

        for edge in edges:
            for node in edge:
                count[node] = count.get(node, 0) + 1

        for node, frequency in count.items():
            if frequency == len(edges):
                return node

class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        n = len(edges) + 1
        inoutdegree = [0] * n

        for u, v in edges:
            inoutdegree[u - 1] += 1
            inoutdegree[v - 1] += 1
        
        for i in range(n):
            if inoutdegree[i] == n - 1:
                return i + 1
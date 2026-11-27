class Solution:
    def findJudge(self, n: int, trust: list[list[int]]) -> int:
        indegree = [0] * n  # fiduce entranti nel cittadino i
        outdegree = [0] * n # numero delle persone di cui i si fida
        # entrambi indegree e outdegree sono 0-indexed

        for a, b in trust:
            outdegree[a - 1] += 1
            indegree[b - 1] += 1

        for i in range(n):
            if outdegree[i] == 0 and indegree[i] == n - 1:
                return i + 1
        return -1
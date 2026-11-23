class Solution:
    def findMaximizedCapital(self, k: int, w: int, profits: list[int], capital: list[int]) -> int:

        maxHeap = []    # (-profitto, capitale)
        union = [(c,p) for p,c in zip(profits, capital)]
        union.sort()
        C, P = 0, 1
        j = 0
        
        for _ in range(k):
            for i in range(j, len(union)):
                if union[i][C] <= w: 
                    heapq.heappush(maxHeap, -union[i][P])
                    j += 1
                else:
                    break

            if not maxHeap:
                return w

            prof = heapq.heappop(maxHeap)
            w += -prof
        
        return w
# ridurre il problema all'esplorazione di un grafo: matrice m*n con origine in alto a sx (0,0).
# nums1 rappresenta bordo sx e nums2 rappresenta bordo top
class Solution:
    def kSmallestPairs(self, nums1: list[int], nums2: list[int], k: int) -> list[list[int]]:
        m, n = len(nums1), len(nums2)
        res = []
        visited = set((0,0))
        minHeap = [(nums1[0] + nums2[0], 0, 0)] # (somma, i, j)

        while minHeap and len(res) < k:
            somma, i, j = heapq.heappop(minHeap)
            res.append([nums1[i], nums2[j]])

            if i + 1 < m and (i+1, j) not in visited:
                heapq.heappush(minHeap, (nums1[i+1] + nums2[j], i + 1, j))
                visited.add((i+1,j))
            
            if j + 1 < n and (i, j+1) not in visited:
                heapq.heappush(minHeap, (nums1[i] + nums2[j+1], i, j + 1))
                visited.add((i,j+1))
        return res
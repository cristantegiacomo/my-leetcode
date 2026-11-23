class Solution:
    def getFinalState(self, nums: List[int], k: int, multiplier: int) -> List[int]:
        
        res = nums[:]   # fa lo slicing = fare nums.copy()
        minHeap = [(n,i) for i,n in enumerate(nums)]
        heapq.heapify(minHeap)

        for _ in range(k):
            n, i = heapq.heappop(minHeap)
            heapq.heappush(minHeap, (n*multiplier, i))
            res[i] = n * multiplier
        
        return res
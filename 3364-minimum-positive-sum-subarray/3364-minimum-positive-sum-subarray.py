class Solution:
    def minimumSumSubarray(self, nums: List[int], l: int, r: int) -> int:
        minn = float('inf')
        cur_sum = 0
        found = False

        for i in range(l-1):
            cur_sum += nums[i]

        for i in range(r-l+1):
            start, end = 0, l - 1 + i
            if end == len(nums):
                break
            cur_sum += nums[end]
            somma = cur_sum 
            while end < len(nums):
                if somma > 0:
                    found = True
                    minn = min(minn, somma)

                somma -= nums[start]
                start, end = start + 1, end + 1
                if end < len(nums):
                    somma += nums[end]
        
        return minn if found else -1
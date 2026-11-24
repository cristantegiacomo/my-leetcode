class Solution:
    def summaryRanges(self, nums: list[int]) -> list[str]:
        res = []
        l = 0
        
        for r in range(len(nums)):
            if r == len(nums)-1 or nums[r] + 1 != nums[r+1]:
                if l != r:
                    res.append(f"{nums[l]}->{nums[r]}")
                else:
                    res.append(str(nums[l]))
                l = r + 1
            
        return res
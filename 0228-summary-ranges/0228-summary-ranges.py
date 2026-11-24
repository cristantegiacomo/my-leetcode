class Solution:
    def summaryRanges(self, nums: list[int]) -> list[str]:
        res = []
        l = 0
        for r in range(len(nums)):
            if r == len(nums)-1 or nums[r] + 1 != nums[r+1]:
                a, b = str(nums[l]), str(nums[r])
                if a != b:
                    res.append("->".join([a,b]))
                else:
                    res.append(a)
                l = r + 1
            
        return res
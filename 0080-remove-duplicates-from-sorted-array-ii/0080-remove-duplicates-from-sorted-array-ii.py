class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        j = 0
        l = r = 0

        while r < len(nums):
            if nums[l] == nums[r]:
                cnt = r - l + 1
                if cnt <= 2:
                    nums[j] = nums[r]
                    j += 1
                r += 1
            else:
                l = r
            
        return j




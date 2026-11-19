class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        l, r = 1, len(nums)-2  
        if len(nums) == 1:
            return nums[0]
        if nums[-1] != nums[-2]:
            return nums[-1]
        if nums[0] != nums[1]:
            return nums[0]


        while l <= r:
            m = (l + r) // 2
 
            if nums[m] != nums[m+1] and nums[m] != nums[m-1]:
                return nums[m]

            if nums[m] == nums[m-1]:    # m inizio duplicato
                m -= 1

            if m%2 != 0:    # se dispari a sx c'è unico
                r = m - 1
            else:           # se pari a dx c'è unico
                l = m + 2




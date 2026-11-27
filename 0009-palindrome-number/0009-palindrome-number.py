class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0 or (x %10 == 0 and x != 0):
            return False

        div = 1
        while x // div > 0:
            div *= 10
        div //= 10
        
        xx = x
        num = 0
        while xx:    # scomposizione decine, unità
            d, u = xx // 10, xx % 10
            num += u * div
            div //= 10
            xx = d

        return num == x
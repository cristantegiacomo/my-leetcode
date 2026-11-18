class Solution:
    def isHappy(self, n: int) -> bool:
        slow, fast = n, self.sumSquares(n)

        while slow != fast: 
            slow = self.sumSquares(slow)
            fast = self.sumSquares(self.sumSquares(fast))
        
        return True if fast == 1 else False


    def sumSquares(self, n):
        somma = 0

        while n != 0:
            last_dig = n % 10
            somma += last_dig ** 2
            n = n // 10
        return somma
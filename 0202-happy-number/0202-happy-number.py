class Solution:
    def isHappy(self, n: int) -> bool:
        
        seen = set()

        while n != 1:
            if n in seen:
                return False
            seen.add(n)
            n_string = str(n)
            somma = 0
            for dig in n_string:
                d = int(dig)
                somma += d**2
            n = somma

        return True
                

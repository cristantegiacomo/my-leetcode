class Solution:
    def reverseBits(self, n: int) -> int:
        inv = []
        i = 0
        num = 0

        while n:    
            q = n // 2
            r = n % 2
            inv.append(r)  # appendendo all'inizio viene fuori la stringa invertita
            n = q
            i += 1
        while len(inv) < 32:
            inv.append(0)

        res = 0
        for i in range(32):
            p = 31 - i
            if inv[i] == 1:
                res += 2 ** p
        return res

            
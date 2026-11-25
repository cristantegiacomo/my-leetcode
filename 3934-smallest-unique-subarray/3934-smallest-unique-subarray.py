# Suffix Array
class Solution:
    def smallestUniqueSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        base = max(max(nums), n) + 2
        rk = nums[:]
        sa = [i for i in range(n)] # i indica l'idx iniziale del suffisso
        k = 1
        # sa[rk[i]] == i
        # rk[sa[i]] == r

        # 1. Prefix Doubling
        while True:
            key = [rk[i] * base + (rk[i + k] + 1 if i + k < n else 0) for i in range(n)]
            # ordino in asc in base al valore di key, la variabile key rimane invariata
            sa.sort(key=lambda x: key[x]) 
            # metodo alternativo:
            # tpl = [(k, i) for i, k in enumerate(key)]
            # tpl.sort()
            # sa = [ i for k, i in tpl]
            new = [0] * n   # Coordinate Compression per key --> new
            for r in range(1, n):
                new[sa[r]] = new[sa[r - 1]] + (key[sa[r]] != key[sa[r - 1]])  # + 1 se diversi (True), + 0 se uguali (False)
            rk = new
            # se ogni rango è diverso quindi 0 <= rk[i] < n --> non ho più duplicati
            if rk[sa[-1]] == n - 1:
                break
            k <<= 1 # k *= 2

        # 2. Kasai
        lcp = [0] * (n + 1)
        h = 0
        for i in range(n):
            if rk[i] == 0:
                h = 0
                continue
            j = sa[rk[i] - 1]   #rk[i] - 1 --> suffisso precedente (sopra nella tabella)
            while i + h < n and j + h < n and nums[i + h] == nums[j + h]:
                h += 1
            lcp[rk[i]] = h
            if h > 0:
                h -= 1

        # 3. risultato
        res = n
        for r in range(n):
            mx = max(lcp[r], lcp[r + 1] if r + 1 < n else 0)
            # sa[r] == i --> quindi se è valido (rientra nella lunghezza dell'array)
            if 1 + mx <= n - sa[r]: 
                res = min(res, 1 + mx)
        
        return res
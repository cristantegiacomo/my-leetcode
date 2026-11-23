class ProductOfNumbers:

    def __init__(self):
        self.prods = []
        self.idxs_zeros = []


    def add(self, num: int) -> None:
        p = num
        if num == 0:
            p = 1
            self.idxs_zeros.append(len(self.prods))
        last = self.prods[-1] if self.prods else 1
        self.prods.append(p * last)

        
    def getProduct(self, k: int) -> int:
        idx_curr = len(self.prods) - k
        last_zero = self.idxs_zeros[-1] if self.idxs_zeros else -1

        if idx_curr > last_zero:
            if idx_curr == 0:
                return self.prods[-1]
            else:
                return self.prods[-1] // self.prods[idx_curr - 1]
        else:
            return 0

# Your ProductOfNumbers object will be instantiated and called as such:
# obj = ProductOfNumbers()
# obj.add(num)
# param_2 = obj.getProduct(k)
class Solution:
    def canAliceWin(self, n: int) -> bool:
        alice, bob = 10, 9
        i = 0

        while True:
            print(n)
            if i%2 == 0:
                n -= alice
                if n < 0:
                    return False
                alice -= 2
            else:
                n -= bob
                if n < 0:
                    return True
                bob -= 2
            i += 1
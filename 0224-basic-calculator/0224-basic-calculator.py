class Solution:
    def calculate(self, s: str) -> int:
        s = s.replace(" ", "")
       
        def solve(sign, l):
            segno = 1
            somma = 0
            r = l
            while r < len(s):
                if s[r] == "-":
                    segno = -1
                elif s[r] == "+":
                    segno = 1
                elif s[r] == "(":
                    add, p = solve(segno, r+1)
                    somma += add
                    r = p
                elif s[r] == ")":
                    return (somma*sign, r)
                else:
                    num_stringa = []
                    while r < len(s) and s[r] in "0123456789": #48
                        num_stringa.append(s[r])
                        r += 1
                    num = int("".join(num_stringa)) * segno
                    somma += num
                    r -= 1
                r += 1
            return (somma*sign, r)
        
        return solve(1,0)[0]
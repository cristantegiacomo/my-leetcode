class Solution:
    def checkString(self, s: str) -> bool:
        found_b = False
        for i in range(len(s)):
            if s[i] == "b" and not found_b:
                found_b = True
            if s[i] == "a" and found_b:
                return False
        return True
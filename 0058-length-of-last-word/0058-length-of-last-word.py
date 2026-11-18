class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        cnt = last_cnt = 0
        for i in range(len(s)):
            if s[i] == " ":
                if cnt > 0:
                    last_cnt = cnt
                cnt = 0
            else:
                cnt += 1
                if i == len(s)-1:
                    last_cnt = cnt
        
        return last_cnt
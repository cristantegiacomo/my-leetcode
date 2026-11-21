class Solution:
    def assignUmbrella(self, rain: list[int]) -> list[str]:
        n = len(rain)
        answer = [""] * n
        bob = alice = 0

        for i in range(len(rain)):
            if i < n-1 and rain[i] == 1 and rain[i+1] == 1 and alice <= bob:
                answer[i] = "Alice"
                alice += 1
            elif (i == n-1 and rain[i] == 1) or rain[i] == 1:
                answer[i] = "Bob"
                bob += 1
            else:
                answer[i] = "None"

        return answer
class Solution:
    def trap(self, height: list[int]) -> int:
        res = 0
        pavimento = []  # altezza, idx

        for i in range(len(height)):
            while pavimento and height[i] >= pavimento[-1][0]:
                h_low, i_low = pavimento.pop()
                if pavimento:
                    alt_diff = min(pavimento[-1][0], height[i]) - h_low
                    base = i - pavimento[-1][1] - 1
                    res += alt_diff * base

            pavimento.append( (height[i], i) )


        return res

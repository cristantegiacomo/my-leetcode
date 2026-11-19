class Solution:
    def trap(self, height: list[int]) -> int:
        res = 0
        pavimento = []  # idx

        for i in range(len(height)):
            while pavimento and height[i] >= height[pavimento[-1]]:
                i_low = pavimento.pop()
                if pavimento:
                    alt_diff = min(height[pavimento[-1]], height[i]) - height[i_low]
                    base = i - pavimento[-1] - 1
                    res += alt_diff * base

            pavimento.append(i)

        return res
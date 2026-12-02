class Solution:
    def trap(self, height: List[int]) -> int:
        l_wall = 0
        r_wall = 0
        n = len(height)
        max_l_heights = [0] * n
        max_r_heights = [0] * n

        for i in range(n):
            j = -i - 1
            max_l_heights[i] = l_wall
            max_r_heights[j] = r_wall
            l_wall = max(l_wall, height[i])
            r_wall = max(r_wall, height[j])

        total = 0
        for i in range(n):
            pot = min(max_l_heights[i], max_r_heights[i])
            total += max(0, pot - height[i])

        return total
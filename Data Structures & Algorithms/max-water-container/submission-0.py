class Solution:
    def maxArea(self, heights: List[int]) -> int:
        min_height = 0
        width = 0
        area = 0
        max_area = 0
        l = 0
        r = len(heights) - 1

        while (l < r):
            min_height = min(heights[l], heights[r])
            width = r - l
            area = min_height * width

            if area > max_area:
                max_area = area
            
            if heights[l] >= heights[r]:
                r -= 1
            else:
                l += 1

        return max_area
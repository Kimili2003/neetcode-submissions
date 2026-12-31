class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l,r = 0, len(heights)-1
        currentWaterMax = 0

        while l< r:
            area = min(heights[l], heights[r]) * abs(l-r)
            currentWaterMax = max(currentWaterMax, area)

            if heights[l] <= heights[r]:
                l += 1
            else:
                r -= 1

        

        return currentWaterMax
        
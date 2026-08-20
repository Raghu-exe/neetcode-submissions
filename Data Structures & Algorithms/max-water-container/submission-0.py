class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        i = 0
        j = len(heights)-1
        res = 0

        while i < j:

            area = (j-i) * min(heights[i], heights[j])
            res = max(res, area)
            
            if heights[i] < heights[j]:
                i+=1
            elif heights[j] <= heights[i]:
                j-=1

            

        return res

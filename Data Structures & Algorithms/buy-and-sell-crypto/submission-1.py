class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        currDiff = 0
        buyCost = float('inf')
        
        for price in prices:
            
            if price < buyCost:
                # print("price", price)
                # print("buyCost", buyCost)
                buyCost = price
            
            if price > buyCost and price - buyCost > currDiff :
                # print("price", price)
                # print("buyCost", buyCost)
                currDiff = price - buyCost
                # print(currDiff)
                
            

            

            
        return currDiff
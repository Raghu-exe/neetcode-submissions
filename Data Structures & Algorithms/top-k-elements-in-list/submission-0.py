class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        numsDict = {}
        
        for num in nums:
            numsDict[num] = numsDict.get(num, 1) + 1

        numsDict = dict(sorted(numsDict.items(), key=lambda item: item[1], reverse=True))
        
        return list(numsDict.keys())[:k]
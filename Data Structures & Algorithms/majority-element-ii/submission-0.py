class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        
        freq = {}
        final = []

        for i in nums:
            if i in freq.keys():
                freq[i] += 1
            else:
                freq[i] = 1

        count = len(nums)//3

        for i in freq.keys():
            if freq[i] > count:
                final.append(i)

        return final
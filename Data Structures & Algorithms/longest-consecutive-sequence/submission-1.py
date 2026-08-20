class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        if not nums:
            return 0
        
        cntr = {}
        current = 0

        for val in nums:
            if val - 1 not in nums:
                cntr[val] = 1
                current = val
                while current + 1 in nums:
                    current += 1
                    cntr[val] += 1

        

        print(max(cntr.values()))
        return max(cntr.values())
        


class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        n = len(nums)
        freq = n//2

        for num in nums:
            if nums.count(num) > freq:
                return num

        return 0
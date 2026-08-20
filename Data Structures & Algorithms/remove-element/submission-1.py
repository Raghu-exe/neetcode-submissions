class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        
        while(val in nums):
            idx = nums.index(val)
            nums.pop(idx)
        
        return len(nums)


                
        # [ 1, 2, 3]

        # k = 0
        # for i in range(len(nums)):
        #     if nums[i] != val:
        #         nums[k] = nums[i]
        #         k+=1

        # return k
        # [0, 1]

        return len(nums)
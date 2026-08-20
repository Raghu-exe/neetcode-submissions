class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        targetNum = 0
        
        for i, num in enumerate(numbers):
            diff = target - num
            if diff in numbers and diff > num:
                targetNum = numbers.index(diff)
                return [i+1, targetNum+1] 
            
        return []
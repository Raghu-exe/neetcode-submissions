class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        targetNum = 0
        ptr = len(numbers)-1
        i = 0
        
        while i < ptr:
            if (numbers[i] + numbers[ptr] > target):
                ptr = ptr-1
            
            elif ( numbers[i] + numbers[ptr] < target):
                i += 1

            else:
                return[i+1, ptr+1]

        return []
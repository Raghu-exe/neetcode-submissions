class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        if len(s1) > len(s2):
            return False

        charFreqS1 = {}
        for char in s1:
            charFreqS1[char] = charFreqS1.get(char, 0) + 1
        
        charFreqS2 = {}
        for idx in range(len(s1)):
            char = s2[idx]
            charFreqS2[char] = charFreqS2.get(char, 0) + 1

        if charFreqS1 == charFreqS2:
            return True
        
        i = 0
        j = len(s1)
        
        while ( j < len(s2)):
            charFreqS2[s2[j]] = charFreqS2.get(s2[j], 0) + 1

            charFreqS2[s2[i]] -= 1

            if charFreqS2[s2[i]] == 0:
                del charFreqS2[s2[i]]

            i+= 1
            j+= 1

            if charFreqS2 == charFreqS1:
                return True

        return False

            
            



            
            
        


                
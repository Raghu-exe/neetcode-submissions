class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        charFreq = {}
        i = 0
        length = 0

        for j in range(len(s)):
            
            if s[j] not in charFreq:
                charFreq[s[j]] = 1
            else:
                charFreq[s[j]] += 1
            
            replacement = (j - i + 1) - max(charFreq.values())
            while replacement > k:
                charFreq[s[i]] -= 1
                i += 1
                replacement = (j - i + 1) - max(charFreq.values())

           
            length = max((j - i + 1), length)
            
            

        return length


             
    
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        sortedValDict = {}

        for word in strs:
            sortedWord = "".join(sorted(word))

            if sortedWord not in sortedValDict.keys():
                sortedValDict[sortedWord] = [word]
            else:
                sortedValDict[sortedWord].append(word)

        return list(sortedValDict.values())
       
                


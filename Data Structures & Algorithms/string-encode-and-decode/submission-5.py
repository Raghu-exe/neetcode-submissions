class Solution:

    def encode(self, strs: List[str]) -> str:

        if strs == []:
            return "[]"
        
        if strs == [""]:
            return ""

        encoded_strs = ""
        for i, word in enumerate(strs):
            encoded_strs += word

            if i != len(strs)-1:
                encoded_strs += '†'

        return encoded_strs

    def decode(self, s: str) -> List[str]:

        if s == "[]":
            return []
        if s == "":
            return [""]
        
        return s.split('†')

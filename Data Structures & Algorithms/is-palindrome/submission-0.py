class Solution:
    def isPalindrome(self, s: str) -> bool:
        # stripped = "".join(s.split())
        clean = re.sub(r"[^a-zA-z0-9]","",s)
        clean = clean.lower()

        for i in range(0, len(clean)//2):
            if ( clean[i] != clean[len(clean) - i - 1]):
                print(clean[i])
                print(clean[len(clean)-i-1])
                return False
        return True
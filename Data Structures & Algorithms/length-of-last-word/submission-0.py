class Solution:
    def lengthOfLastWord(self, s: str) -> int:
     k=len(s.split()[-1])
     return k
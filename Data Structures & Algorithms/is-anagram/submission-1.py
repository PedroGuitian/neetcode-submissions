class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        sFreq = Counter(s)
        tFreq = Counter(t)

        for letter in s:
            if sFreq.get(letter, 0) != tFreq.get(letter,0):
                return False

        return True


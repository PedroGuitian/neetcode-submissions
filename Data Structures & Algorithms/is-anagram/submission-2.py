class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        sCount, tCount = {}, {}

        for i in range(len(s)):
            sCount[s[i]] = 1 + sCount.get(s[i], 0)
            tCount[t[i]] = 1 + tCount.get(t[i], 0)

        if tCount != sCount:
            return False

        return True

        # sFreq = Counter(s)
        # tFreq = Counter(t)

        # if tFreq != sFreq:
        #     return False

        # return False

        # for letter in s:
        #     if sFreq.get(letter, 0) != tFreq.get(letter,0):
        #         return False

        # return True


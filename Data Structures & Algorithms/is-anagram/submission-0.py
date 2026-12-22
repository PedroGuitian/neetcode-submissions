class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        dict_s = defaultdict(int)
        dict_t = defaultdict(int)

        for char in s:
            dict_s[char] += 1
        for char in t:
            dict_t[char] += 1

        for char in s:
            num_s = dict_s.get(char, 0)
            num_t = dict_t.get(char, 0)

            if num_s != num_t:
                return False

        return True
            
        
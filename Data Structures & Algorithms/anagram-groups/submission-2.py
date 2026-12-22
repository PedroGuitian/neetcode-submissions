class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        resultMap = defaultdict(list)

        for word in strs:
            key = tuple(sorted(word))
            resultMap[key].append(word)
        return list(resultMap.values())
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = defaultdict(int)
        result = []

        for num in nums:
            freq[num] = 1 + freq.get(num, 0)
        for i in range(k):
            highest = max(freq, key=freq.get)
            result.append(highest)
            freq.pop(highest, None)
        return result
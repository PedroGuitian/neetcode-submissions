class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        answer = []
        temp_map = {}

        for i in range(len(nums)):
            pot_sum = target - nums[i]
            if pot_sum not in temp_map:
                temp_map[nums[i]] = i
            else:
                answer.append(temp_map[pot_sum])
                answer.append(i)
                return answer
        
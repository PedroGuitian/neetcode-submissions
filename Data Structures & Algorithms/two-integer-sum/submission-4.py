class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        sumMap = {}
        j = -1
        for i in range(len(nums)):
            sumMap[nums[i]] = i
        print(sumMap)

        for i in range(len(nums)):
            targetSum = target - nums[i]
            if targetSum in sumMap and i != sumMap.get(targetSum, 0):
                j = sumMap.get(targetSum, 0)
                return [i, j]



   

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        res ={}
        for i in range(len(nums)):
            diffrent = target - nums[i]
            if diffrent in res:
                return [res[diffrent] , i]
            res[nums[i]] = i

        
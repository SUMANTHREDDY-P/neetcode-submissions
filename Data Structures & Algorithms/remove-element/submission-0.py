class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        j = 0
        for num in range(len(nums)):
            if nums[num] != val:
                nums[j] = nums[num]
                j  += 1
        return j

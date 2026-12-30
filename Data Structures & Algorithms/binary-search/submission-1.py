class Solution:
    def search(self, nums: List[int], t: int) -> int:
        l , r = 0 , len(nums) -1
        while l <= r  :
            m = l + (r - l) //2 
            if nums[m] == t:
                return m 
            elif nums[m] > t:
                r -= 1
            else:
                l += 1
        return -1

        
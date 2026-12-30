class Solution:
    def fourSum(self, nums: List[int], t: int) -> List[List[int]]:
        nums.sort()
        n = len(nums)
        res = []
        for i,a in enumerate(nums):
            if i > 0 and a ==nums[i - 1]:
                  continue
            for j in range(i + 1, n):
                if j > i + 1 and nums[j] == nums[j - 1]:
                      continue
            
                l,r = j + 1  , n -1
                while l < r:
                    if a + nums[j] +nums[l] + nums[r] < t:
                        l += 1
                    elif a + nums[j] +nums[l] + nums[r] > t:
                        r -=1
                    else:
                        res.append([a, nums[j], nums[l], nums[r]])
                        l += 1
                        r -= 1
                        while l < r and nums[l] == nums[l - 1]:
                            l += 1
                        while l < r and nums[r] == nums[r + 1]:
                            r -=1
        return res


        
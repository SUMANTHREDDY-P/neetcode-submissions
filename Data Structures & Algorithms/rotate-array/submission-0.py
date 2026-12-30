class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        k %= n
        def swap_numbers(l:int,r:int)-> None:
            while l < r:
                nums[l] , nums[r] = nums[r] , nums[l]
                l,r = l+1, r-1
        swap_numbers(0,n-1)
        swap_numbers(0, k-1)
        swap_numbers(k,n-1)
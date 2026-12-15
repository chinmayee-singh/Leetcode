class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        nums.reverse()
        n = len(nums)
        if k > n :
            k = k % n
        nums[:k] = reversed(nums[:k]) 
        nums[k:] = reversed(nums[k:])  

        return nums      
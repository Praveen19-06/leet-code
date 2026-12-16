
class Solution:
    def sortColors(self, nums):
        left = 0
        right = 1

        while right < len(nums):
            if nums[left] > nums[right]:
                nums[left], nums[right] = nums[right], nums[left]
                left = 0
                right = 1
            else:
                left += 1
                right += 1

        return nums

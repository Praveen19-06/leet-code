class Solution(object):
    def searchInsert(self, nums, target):

        if target<=nums[0]:
                return 0
        if target==nums[len(nums)-1]:
            return len(nums)-1

        for i in range(len(nums)-1):
                  
            if target == nums[i]:
                return i
            elif target>nums[i] and target<nums[i+1]:
                return i+1
            
        return len(nums)
        
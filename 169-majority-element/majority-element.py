class Solution(object):
    def majorityElement(self, nums):
        

        nums.sort()
        ans=len(nums)//2
        return nums[ans]


        
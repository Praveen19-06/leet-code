class Solution(object):
    def search(self, nums, target):

            l=0
            r=len(nums)-1
            while l<=r:
                mid=(l+r)//2
                if target==nums[mid]:
                    return mid
                if target>nums[mid]:
                    l=mid+1
                if target<nums[mid]:
                    r=mid-1 
                           
            return -1

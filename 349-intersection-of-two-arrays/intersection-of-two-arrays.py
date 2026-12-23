class Solution(object):
    def intersection(self, nums1, nums2):
      
        ans = set(nums1).intersection(set(nums2))

        return(list(ans))
        
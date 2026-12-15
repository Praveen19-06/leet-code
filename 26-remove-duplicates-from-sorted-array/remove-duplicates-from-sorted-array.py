class Solution(object):
    def removeDuplicates(self, nums):

        new_arr = []

        if not nums:
            return 0

        left = 0
        right = left + 1

        while right < len(nums):
            if nums[left] == nums[right]:
                left += 1
                right = left + 1

            else:
                new_arr.append(nums[left])
                left = right
                right = left + 1

        new_arr.append(nums[left])

        for i in range(len(new_arr)):
            nums[i] = new_arr[i]

        return len(new_arr)
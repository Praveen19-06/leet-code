class Solution(object):
    def containsDuplicate(self, num):
        num.sort()
   
        left=0
        right=left+1
        while left<right and right<len(num):
            
            if num[left]==num[right]:
                return True
                left+=1
                right=left+1
            else:
                left+=1
                right=left+1
        return False  
        
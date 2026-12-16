class Solution(object):
    def threeSum(self, nums):
      

            nums.sort()
            new_arr=[]

            for i in range(len(nums)-2):
                left=i+1
                right=len(nums)-1

                while left<right:
                    ans=nums[i]+nums[left]+nums[right]
                    if ans==0:
                        new_arr.append([nums[i],nums[left],nums[right]])
                        left+=1
                        right-=1
                    elif ans<0:
                        left+=1
                    elif ans>0:
                        right-=1    
            
            final=[]
            for x in range(len(new_arr)):
                if new_arr[x] not in final:
                    final.append(new_arr[x])           
            return final

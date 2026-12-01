class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        nums=sorted(nums)
        result=[]

        if not nums:
            return[]

        count=1
        for i in range(0,len(nums)-1):
            if nums[i]==nums[i+1]:
                count+=1
            else:
                result.append([nums[i],count])
                count=1
        result.append([nums[-1], count])
        
        numbers=[]

        for i in range(0,len(result)):
            if result[i][1]>(len(nums)/3):
                numbers.append(result[i][0])
        
        return numbers
                
            

        
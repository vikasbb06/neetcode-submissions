class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        counts=Counter({0:1})
        current_sum=0
        total_subarrays=0
        
        for num in nums:
            current_sum+=num
            total_subarrays+=counts[current_sum-k]
            counts[current_sum]+=1

        return total_subarrays


        
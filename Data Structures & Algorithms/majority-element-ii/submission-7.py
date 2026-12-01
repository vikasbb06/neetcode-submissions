class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        map=defaultdict(int)
        result=[]

        for i in nums:
            map[i] += 1

        for num,i in map.items():
            if i>(len(nums)/3):
                result.append(num)

        return result
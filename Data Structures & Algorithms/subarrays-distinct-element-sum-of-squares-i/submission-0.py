class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        temp=0
        for i in range(len(nums)):
            for j in range(i , len(nums)):
                distinct=len(set(nums[i:j+1]))
                temp+=distinct * distinct
        return temp



class Solution:
    def divideArray(self, nums: List[int]) -> bool:
        freq={}
        for num in nums:
            if num in freq:
                freq[num]+=1
            else:
                freq[num]=1
        for num in freq.values():
            if num%2==1:
                return False

        return True           
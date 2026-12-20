class Solution:
    def findLucky(self, arr: List[int]) -> int:
        freq={}
        temp=[]
        for num in arr:
            if num in freq:
                freq[num]+=1
            else:
                freq[num]=1
        for num in freq:
            if num ==freq[num]:
                temp.append(num)
        
        if len(temp)==0:
            return -1
        
             
        
        return max(temp)

           
class Solution:
    def relativeSortArray(self, arr1: List[int], arr2: List[int]) -> List[int]:
        temp=[]
        temp1=[]
        for num in arr2:
            for i in arr1:
                if i == num:
                    temp1.append(i)

        for num in arr1:
            if num not in arr2:
                temp.append(num)
        
        temp.sort()
        
        

        return temp1+temp
class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        freq={}
        for i in edges:
            for j in i:
                freq[j]=freq.get(j,0)+1
        for i in freq:
            if(freq[i]>1):
                return i
            
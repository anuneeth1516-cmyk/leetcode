class Solution:
    def subarraysDivByK(self, nums: list[int], k: int) -> int:
        freq={0:1}
        count=0
        curr=0
        for i,num in enumerate(nums):
            curr+=num
            rem=curr%k
            if(rem in freq):
                count+=freq[rem]
                freq[rem]+=1
            else:
                freq[rem]=1
        return count
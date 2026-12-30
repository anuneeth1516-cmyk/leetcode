class Solution:
    def checkSubarraySum(self, nums: list[int], k: int) -> bool:
        freq={0:-1}
        curr=0
        for i,num in enumerate(nums):
            curr+=num
            rem=curr%k
            if(rem in freq):
                if(i-freq[rem]>=2):
                    return True
            else:
                freq[rem]=i
        return False
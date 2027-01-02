class Solution:
    def longestValidSubarray(self, nums: list[int]) -> int:
        max_len=0
        pre=[0]
        for i in nums:
            pre.append(pre[-1]+i)
        for i in range(len(nums)):
            freq={}
            for j in range(i,len(nums)):
                freq[nums[j]] = freq.get(nums[j], 0) + 1
                s=pre[j+1]-pre[i]
                length=j+1-i
                if s % length == 0:
                    avg = s // length
                    if freq.get(avg, 0) == 0:
                        max_len = max(max_len, length)
        return max_len
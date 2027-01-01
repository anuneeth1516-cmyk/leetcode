class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        arr1=[0]
        for i in nums[::-1]:
            arr1.append(arr1[-1]+i)
        arr1.reverse()
        total=sum(nums)
        left_sum=0
        pivot=0
        for i in range(len(nums)):
            if(left_sum==arr1[i]-nums[i]):
                return i
            left_sum+=nums[i]
        return -1
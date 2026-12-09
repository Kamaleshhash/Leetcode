class Solution(object):
    def pivotIndex(self, nums):
        t = sum(nums)
        l = 0
        for i in range(len(nums)):
            right= t - l -nums[i]

            if right == l:
                return i

            l += nums[i]
        return -1

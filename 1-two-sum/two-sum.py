class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        mpp = {}
        n = len(nums)

        for i in range(n):
            need = target - nums[i]
            if need in mpp:
                return [mpp[need], i]
            mpp[nums[i]] = i    
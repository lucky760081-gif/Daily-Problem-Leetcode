class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        
        for i in range(len(nums)):
            sum1 = 0
            for j in range(i+1,len(nums)):
                tar = nums[i] + nums[j]
                if tar == target:
                    return [i,j]
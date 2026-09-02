class Solution(object):
    def twoSum(self, nums, target):

        seen = {}

        for i, x in enumerate(nums):
            needed = target - x

            if needed in seen:
                return [seen[needed], i]

            seen[x] = i


            
        
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d = {nums[0]:0}
        for i in range(1,len(nums)):
            temp = target - nums[i]
            if temp in d:
                return [d[temp], i]
            d[nums[i]] = i

        return -1

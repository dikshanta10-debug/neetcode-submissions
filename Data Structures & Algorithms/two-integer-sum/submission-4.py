class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d = {}
        for i, num in enumerate(nums):
            b = target - num
            if b in d:
                return [d[b], i]
            d[num] = i
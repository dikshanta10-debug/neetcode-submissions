class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = [0] * len(nums)            # create the list at full size first
        zeros = nums.count(0)

        if zeros > 1:                  # two or more zeros: every answer is 0
            return n

        if zeros == 1:                 # one zero: only that position gets a non-zero answer
            z = nums.index(0)          # where the zero is
            product = 1
            for i in range(len(nums)):
                if i != z:             # multiply everything except the zero
                    product *= nums[i]
            n[z] = product
            return n

        total = math.prod(nums)        # no zeros: divide the total by each number
        for i in range(len(nums)):
            n[i] = total // nums[i]    # // keeps it a whole number
        return n

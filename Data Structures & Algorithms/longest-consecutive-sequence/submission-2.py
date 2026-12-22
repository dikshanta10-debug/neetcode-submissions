class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        sort = sorted(nums)
        count = 1
        best = 1

        for i in range(1, len(sort)):
            if sort[i] == sort[i - 1]:          # duplicate: skip it
                continue
            elif sort[i] == sort[i - 1] + 1:    # next in the sequence
                count += 1
            else:                               # gap: start a new run
                count = 1
            best = max(best, count)

        return best

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)      # O(1) lookups, duplicates removed
        best = 0

        for num in num_set:
            if num - 1 not in num_set:       # num starts a sequence
                length = 1
                while num + length in num_set:   # count upward
                    length += 1
                best = max(best, length)

        return best
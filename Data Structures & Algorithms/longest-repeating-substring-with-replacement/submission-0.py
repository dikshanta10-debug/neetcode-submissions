class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        left = 0
        best = 0
        for right in range(len(s)):
            count[s[right]] = count.get(s[right], 0) + 1      # letter enters

            while (right - left + 1) - max(count.values()) > k:   # too many changes needed
                count[s[left]] -= 1                            # letter leaves
                left += 1

            best = max(best, right - left + 1)
        return best
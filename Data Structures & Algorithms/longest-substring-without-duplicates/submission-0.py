class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        e = set()
        left = 0
        best = 0
        for right in range(len(s)):
            while s[right] in e:
                e.remove(s[left])
                left += 1
            e.add(s[right])
            best = max(best, len(e))
        return best
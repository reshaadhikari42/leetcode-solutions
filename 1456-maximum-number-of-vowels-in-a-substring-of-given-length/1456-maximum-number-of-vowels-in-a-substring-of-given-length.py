class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        l, r = 0, 0
        count = 0
        maxCount = 0
        while r < len(s):
            while r-l+1 <= k:
                if s[r] == 'a' or s[r] == 'e' or s[r] == 'i' or s[r] == 'o' or s[r] == 'u':
                    count += 1
                r += 1
            maxCount = max(maxCount, count)
            if s[l] == 'a' or s[l] == 'e' or s[l] == 'i' or s[l] == 'o' or s[l] == 'u':
                count -= 1
            l += 1
        return maxCount
            
class Solution(object):
    def longestPalindrome(self, s):
        freq = {}

        for char in s:
            freq[char] = freq.get(char, 0) + 1

        odd = False
        res = 0

        for char in freq:
            val = freq[char]

            if val % 2 == 0:
                res += val
            else:
                res += val - 1
                odd = True

        
        if odd:
            return res + 1

        return res
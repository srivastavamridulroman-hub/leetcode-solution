class Solution(object):
    def firstUniqChar(self, s):
        """
        :type s: str
        :rtype: int
        """
        n = len(s)
        freq = {}

        for i in range(n):
            freq[s[i]] = freq.get(s[i],0) + 1


        for i in range(n):
            if freq[s[i]]==1:
                return i

        return -1            
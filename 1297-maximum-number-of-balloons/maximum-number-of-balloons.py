class Solution(object):
    def maxNumberOfBalloons(self, s):

        have = {}

        for char in s:
            have[char] = have.get(char,0) + 1

        need = {
            'b':1, 'a':1, 'l':2, 'o':2, 'n':1
        }    

        res = float('inf')

        for char in need:
            freq_need = need[char]
            freq_have = have.get(char,0)

            times = freq_have // freq_need

            res = min(res,times)

        return res    
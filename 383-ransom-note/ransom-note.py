class Solution(object):
    def canConstruct(self, ransomNote, magazine):

        have = {}
        need = {}

        # Count ransomNote characters
        for i in ransomNote:
            need[i] = need.get(i, 0) + 1

        # Count magazine characters
        for j in magazine:
            have[j] = have.get(j, 0) + 1

        # Compare frequencies
        for i in need:
            freq_need = need[i]
            freq_have = have.get(i, 0)

            if freq_have < freq_need:
                return False

        return True
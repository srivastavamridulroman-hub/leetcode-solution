class Solution(object):

    def first(self, nums, target):
        low = 0
        high = len(nums) - 1
        res = -1

        while low <= high:
            guess = (low + high) // 2

            if nums[guess] < target:
                low = guess + 1

            elif nums[guess] > target:
                high = guess - 1

            else:
                res = guess
                high = guess - 1

        return res

    def last(self, nums, target):
        low = 0
        high = len(nums) - 1
        res = -1

        while low <= high:
            guess = (low + high) // 2

            if nums[guess] < target:
                low = guess + 1

            elif nums[guess] > target:
                high = guess - 1

            else:
                res = guess
                low = guess + 1

        return res

    def searchRange(self, nums, target):
        first = self.first(nums, target)
        last = self.last(nums, target)

        return [first, last]
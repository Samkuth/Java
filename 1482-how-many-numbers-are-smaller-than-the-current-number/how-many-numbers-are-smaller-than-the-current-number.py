'''
class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
'''

class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        sm = [0] * len(nums)
        for id, num in enumerate(nums):
            i = 0
            while i < len(nums):
                if nums[i] < num:
                    sm[id] += 1
                i += 1
        return sm
'''
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
'''

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        for i, ival in enumerate(nums):
            for j, jval in enumerate(nums):
                if i == j:
                    continue
                if ival + jval == target:
                    return([i, j])
                    exit()


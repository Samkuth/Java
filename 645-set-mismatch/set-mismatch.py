'''
class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
'''

class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:

        noDup = list(dict.fromkeys(nums))
        n = len(noDup) + 1
        expected = n * (n+1)//2
        actual = sum(noDup)
        miss = abs(actual - expected)

        counter = {}
        for num in nums:
            counter[num] = counter.get(num, 0) + 1

        for key, val in counter.items():
            if val > 1: return [key, miss]
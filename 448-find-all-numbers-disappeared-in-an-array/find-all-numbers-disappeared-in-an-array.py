'''
class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
'''

class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        comp = []
        i = 0
        while i<len(nums):
            comp.append(i+1)
            i += 1

        notComm = list(set(comp) - set(nums))     
        return notComm  
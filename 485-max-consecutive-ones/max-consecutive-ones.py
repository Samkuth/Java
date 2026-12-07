"""
class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
"""
class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        count = 0
        maximum = 0

        for num in nums:
            if num == 1:
                count += 1

            if num == 0:
                maximum = max(maximum, count)
                count = 0
        return max(maximum, count)
        i = 0
        while i < len(nums):
            s1.clear()
            s2.clear()
            while nums[i] != 0:
                s1.append(nums[i])
                i += 1

            while nums[i] != 0:
                s2.append(nums[i])
                i += 1

            if sum(z) < sum(s1): z = s1
            if sum(z) < sum(s2): z = s2
            i += 1
        return sum(z)
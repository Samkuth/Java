'''class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
   '''

class Solution:
    def subarraySum(self, nums: list[int], k: int) -> int:
        preSum = 0
        count = 0

        preifx_map = {0:1}

        for i, num in enumerate(nums):
            preSum += num
            tg = preSum - k

            if tg in preifx_map:
                count += preifx_map[tg]

            preifx_map[preSum] = preifx_map.get(preSum, 0) + 1

        return count
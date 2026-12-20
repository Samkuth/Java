'''
class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
    '''
class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        answer = [0] * len(temperatures)
        idx = []

        i = 0
        while i < len(temperatures):
            while idx and temperatures[idx[-1]] < temperatures[i]:
                j = idx.pop()
                answer[j] = i - j
            
            idx.append(i)
            i += 1
        return answer
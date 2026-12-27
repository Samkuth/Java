'''
class Solution:
    def countStudents(self, students: list[int], sandwiches: list[int]) -> int:
'''

from collections import deque
class Solution:
    def countStudents(self, students: list[int], sandwiches: list[int]) -> int:
        q = deque()
        for j in students: q.append(j)
        flag = 0 
        while q and students:
            if q[0] == sandwiches[0]:
                sandwiches.pop(0)
                q.popleft()
                flag = 0
            else:
                q.append(q.popleft())
                flag += 1
                if flag == len(q): break

        return flag
'''
class Solution:
    def exclusiveTime(self, n: int, logs: list[str]) -> list[int]:
'''
class Solution:
    def exclusiveTime(self, n: int, logs: list[str]) -> list[int]:
        call = []
        login = [0]*n
        prev = 0

        for s in logs:
            fid, se, tist = s.split(":")
            tist = int(tist)
            fid = int(fid)

            if se == "start":
                if call:
                    login[call[-1]] += tist - prev
                call.append(fid)
                prev = tist

            else:
                login[call.pop()] += tist - prev + 1
                prev = tist + 1
        return login

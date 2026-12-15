class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort()
        res=[intervals[0]]
        for i in range(1,len(intervals)):
            ci=intervals[i]
            if res[-1][1]<ci[0]:
                res.append(ci)
            else:
                res[-1][1]= max(res[-1][1], ci[1])

        return res            

        
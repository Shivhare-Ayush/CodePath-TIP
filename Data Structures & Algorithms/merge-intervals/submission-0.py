'''
U - We are given a list of tuples and we must merge overlapping and in series intervals
M - Loops, 
P - we need to find a quick way to check intervals. N log N could be good. So we should probably sort the list by start dates. Then we go in order merging all overlapping intervals one by one because we can guarentee when we reach the end of the list we have no more overlap. 
I - 
'''
class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals = sorted(intervals)
        res = [intervals[0]]
        for left, right in intervals[1:]:
            if left <= res[-1][1]:
                res[-1][1] = max(res[-1][1], right)
            else:
                res.append([left,right])
        return res

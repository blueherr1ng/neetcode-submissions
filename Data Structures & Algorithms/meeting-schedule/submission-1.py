"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        #sort by left interval, then 
        #check if any two adjacent intervals overlap with each other
        #return false if yes
        #return true if no (fallthrough at bottom)
        sort_by_start = lambda x : x.start
        sintervs = sorted(intervals, key=sort_by_start)
        for i in range(len(intervals)-1):
            i1 = sintervs[i]
            i2 = sintervs[i+1]
            #intervals dont overlap
            if i1.end <= i2.start: continue 
            return False
        return True

            
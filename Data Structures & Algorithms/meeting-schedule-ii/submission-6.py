"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        count = 0
        minRooms = 0
        starts = sorted([x.start for x in intervals])
        ends = sorted([x.end for x in intervals])

        s = 0
        e = 0
        while s < len(intervals):
            if starts[s] < ends[e]:
                s += 1
                count += 1
            elif starts[s] >= ends[e]:
                e += 1
                count -=1
            minRooms = max(count, minRooms)
        return minRooms
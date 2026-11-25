"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        start = sorted([i.start for i in intervals])
        end = sorted([i.end for i in intervals])
        startIndex = 0
        endIndex = 0
        res, count = 0, 0
        while ( startIndex < len(start) or endIndex < len(end)):
            if(startIndex >= len(start)):
                endIndex += 1
                continue
            elif(endIndex >= len(end)):
                startIndex += 1
                continue
            elif(start[startIndex] < end[endIndex]):
                count += 1
                startIndex +=1
            else:
                endIndex+=1
                count-=1
            res = max(count, res)
        return res
"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, inter: List[Interval]) -> bool:
        if not inter:
            return True
        inter.sort(key=lambda x:x.start)
        p1,p2=inter[0].start,inter[0].end
        for i in range(1,len(inter)):
            if p2>inter[i].start:
                return False
            p1,p2=inter[i].start,inter[i].end
        return True            
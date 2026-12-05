class Solution:
    def isNStraightHand(self, hand, groupSize):
        if len(hand)%groupSize:
            return False

        c=Counter(hand)
        hand.sort()
        for n in hand:
            if c[n]:
                for i in range(n,n+groupSize):
                    if not c[i]:
                        return False
                    c[i]-=1
        return True
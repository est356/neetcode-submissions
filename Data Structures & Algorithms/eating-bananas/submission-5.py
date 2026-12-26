class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        piles.sort()
        l, r = 1, piles[-1]
        minRate = math.inf

        while l <= r:
            rate = (l + r) // 2
            time = 0
            for pile in piles:
                time += math.ceil(pile/rate)
            if time <= h:
                minRate = min(minRate, rate)
                r = rate - 1
            elif time > h:
                l = rate + 1
        return minRate
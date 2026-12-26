class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        dist = []
        res = []
        for p in points:
            dist.append((math.sqrt(p[0]*p[0]+p[1]*p[1]), p))
        heapq.heapify(dist)

        for i in range(k):
            res.append(heapq.heappop(dist)[1])
        return res
            
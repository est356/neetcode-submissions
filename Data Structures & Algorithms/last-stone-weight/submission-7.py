class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [-n for n in stones]
        heapq.heapify(stones)

        while len(stones) > 1:
            first = -heapq.heappop(stones)
            second = -heapq.heappop(stones)

            if first == second:
                continue
            elif first > second:
                heapq.heappush(stones, -(first - second))
            else:
                heapq.heappush(stones, -(second - first))
        if not stones:
            return 0
        return -stones[0]
        
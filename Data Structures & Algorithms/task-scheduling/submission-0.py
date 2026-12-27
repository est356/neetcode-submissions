class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freq = {}
        queue = deque()
        for task in tasks:
            freq[task] = freq.get(task, 0) + 1
        
        heap = []
        for k, v in freq.items():
            heap.append([-v, k])
        heapq.heapify(heap)

        time = 0
        while queue or heap:
            time += 1
            if heap:
                curr = heapq.heappop(heap)
                curr[0] += 1
                if curr[0] < 0:
                    queue.append([curr[0], curr[1], time + n])
            if queue:
                if queue[0][2] == time:
                    q = queue.popleft()
                    heapq.heappush(heap, [q[0], q[1]])
        return time
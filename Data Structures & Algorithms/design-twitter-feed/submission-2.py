class Twitter:

    def __init__(self):
        self.feed = []
        self.time = 0
        self.following = {}

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.feed.append([self.time, userId, tweetId])
        self.time += 1
        

    def getNewsFeed(self, userId: int) -> List[int]:
        heap = []
        heapq.heapify(heap)
        for tweet in self.feed:
            if tweet[1] in self.following.get(userId, []) or tweet[1] == userId:
                heapq.heappush(heap, tweet)
            if len(heap) > 10:
                heapq.heappop(heap)
        res = []
        while heap:
            res.append(heapq.heappop(heap)[2])
        res.reverse()
        return res


    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.following:
            self.following[followerId].add(followeeId)
        else:
            self.following[followerId] = {followeeId}

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)
        

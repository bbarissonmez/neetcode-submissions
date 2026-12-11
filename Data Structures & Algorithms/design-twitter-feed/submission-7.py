from collections import defaultdict
import heapq

class Twitter:

    def __init__(self):
        self.user_following: dict[int, set[int]] = defaultdict(set)
        self.posts: dict[int, list[tuple[int, int]]] = defaultdict(list)
        self.timestamp = 0
        
    def postTweet(self, userId: int, tweetId: int) -> None:
        self.posts[userId].append((tweetId, self.timestamp))
        self.timestamp += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        news = []
        following = self.user_following[userId].union({userId})

        for followed in following:
            news.extend(self.posts[followed])

        return [tweetId for tweetId, timestamp in heapq.nlargest(10, news, key= lambda x: x[1])]
        
        
    def follow(self, followerId: int, followeeId: int) -> None:
        self.user_following[followerId].add(followeeId)
        
    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.user_following[followerId].discard(followeeId)
        

from collections import defaultdict

class Twitter:

    def __init__(self):
        self.user_following: dict[int, set[int]] = defaultdict(set)
        self.posts: dict[int, set[(int, int)]] = defaultdict(set)
        self.timestamp = 0
        
    def postTweet(self, userId: int, tweetId: int) -> None:
        self.posts[userId].add((tweetId, self.timestamp))
        self.timestamp += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        news = []
        following = self.user_following[userId].union({userId})

        for followed in following:
            news.extend(self.posts[followed])

        news.sort(key= lambda x: x[1], reverse= True)
        return [a for (a,b) in news[:10]]
        
    def follow(self, followerId: int, followeeId: int) -> None:
        self.user_following[followerId].add(followeeId)
        
    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.user_following[followerId].discard(followeeId)
        

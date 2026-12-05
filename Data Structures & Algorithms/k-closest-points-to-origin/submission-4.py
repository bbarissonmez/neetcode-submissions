import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        if not points:
            return None
        
        distance = []

        for index, (x, y) in  enumerate(points):
            d = math.sqrt((x**2) + (y**2))
            distance.append([d, index])
        
        heapq.heapify_max(distance)
        print(distance)

        while len(distance) > k:
            heapq.heappop_max(distance)

        print(distance)
        res = []

        for item in distance:
            res.append(points[item[1]])

        return res


        
        

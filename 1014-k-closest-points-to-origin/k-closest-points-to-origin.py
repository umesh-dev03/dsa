class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        import heapq
from typing import List

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        max_heap = []
        
        for x, y in points:
            dist = -(x * x + y * y)
            heapq.heappush(max_heap, (dist, [x, y]))
            
            # Remove the point with the largest distance if size exceeds k
            if len(max_heap) > k:
                heapq.heappop(max_heap)
                
        return [point for (dist, point) in max_heap]


import heapq

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        keep = []
        for x in Counter(s).values():
            heapq.heappush(keep, x)
            if len(keep) > k:
                heapq.heappop(keep)

        return len(s) - sum(keep)

class Solution:
    def findTheDistanceValue(self, arr1: List[int], arr2: List[int], d: int) -> int:
        from bisect import bisect_left

        arr2.sort()
        count = 0

        for num in arr1:
            i = bisect_left(arr2, num)

            if i < len(arr2) and abs(arr2[i] - num) <= d:
                continue

            if i > 0 and abs(arr2[i - 1] - num) <= d:
                continue

            count += 1

        return count

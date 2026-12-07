
class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        arr = list(hamsters)
        count = 0

        for i in range(len(arr)):

            if arr[i] == 'H':

                # Already fed by the left bucket
                if i > 0 and arr[i - 1] == 'B':
                    continue

                # Place bucket on the right
                if i + 1 < len(arr) and arr[i + 1] == '.':
                    arr[i + 1] = 'B'
                    count += 1

                # Otherwise, place bucket on the left
                elif i > 0 and arr[i - 1] == '.':
                    arr[i - 1] = 'B'
                    count += 1

                # Cannot feed this hamster
                else:
                    return -1

        return count

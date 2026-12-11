
class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:

        n = len(s)
        m = len(t)

        if n > m:
            return False

        # Step 1: Prefix matching
        left = [-1] * (n + 1)

        j = 0

        for i in range(n):
            while j < m and s[i] != t[j]:
                j += 1

            if j == m:
                break

            left[i + 1] = j
            j += 1

        # Step 2: Suffix matching
        right = [m] * (n + 1)

        j = m - 1

        for i in range(n - 1, -1, -1):
            while j >= 0 and s[i] != t[j]:
                j -= 1

            if j < 0:
                break

            right[i] = j
            j -= 1

        # Step 3: Check replacement
        for i in range(n):

            prefix_valid = (i == 0 or left[i] != -1)

            suffix_valid = (i == n - 1 or right[i + 1] != m)

            if prefix_valid and suffix_valid:
                if right[i + 1] - left[i] >= 2:
                    return True

        return False

class Solution(object):
    def minimumBuckets(self, hamsters):
        """
        :type hamsters: str
        :rtype: int
        """
        n = len(hamsters)
        buckets = [False] * n
        ans = 0

        for i in range(n):
            if hamsters[i] == 'H':
                if i > 0 and buckets[i - 1]:
                    continue

                if i + 1 < n and hamsters[i + 1] == '.':
                    buckets[i + 1] = True
                    ans += 1
                elif i > 0 and hamsters[i - 1] == '.':
                    buckets[i - 1] = True
                    ans += 1
                else:
                    return -1

        return ans
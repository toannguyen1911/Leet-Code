class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        """
        Input: string with 'H' is hamster, '.' is empty place.
        Output: minimum number of food buckets
        
        O(n) time and O(1) space
        """
        
        res = 0;
        n = len(hamsters);
        i = 0;

        while i < n:
            if hamsters[i] == '.':
                i += 1;
                continue;

            # Prefer placing a bucket on the right
            if i + 1 < n and hamsters[i + 1] == '.':
                res += 1;
                i += 3;  # Bucket feeds current and next hamster
            elif i > 0 and hamsters[i - 1] == '.':
                res += 1;
                i += 1;
            else:
                return -1;

        return res;
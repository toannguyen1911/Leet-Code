class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        """
            Time: O(n)
            Space: O(1)
        """

        res = 0;
        min_diff = float('inf');
        total = sum(nums);
        n = len(nums);
        prefix = 0;
        
        for i, num in enumerate(nums):
            prefix += num;
            left_avg = prefix // (i +1);
            right_avg = (total - prefix) // (n - i - 1) if i < n -1 else 0;

            diff = abs(left_avg - right_avg);

            if diff < min_diff:
                min_diff = diff;
                res = i;

                if diff == 0:
                    break;

        return res;
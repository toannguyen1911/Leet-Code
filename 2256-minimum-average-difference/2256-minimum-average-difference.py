class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        """
        """

        res = 0;
        min_diff = float('inf');
        prefix = [];
        suffix = [];
        n = len(nums);

        for i in range(n):
            pre = nums[i] if not prefix else prefix[-1] + nums[i];
            suf = 0 if not prefix else suffix[-1] + nums[n -i];
            prefix.append(pre);
            suffix.append(suf);
        
        for i in range(n):
            left_avg = prefix[i] // (i +1);
            right_avg = suffix[n -i -1] // (n - i -1 if i < n -1 else 1);
            diff = abs(left_avg - right_avg);

            if diff < min_diff:
                min_diff = diff;
                res = i;

        return res;
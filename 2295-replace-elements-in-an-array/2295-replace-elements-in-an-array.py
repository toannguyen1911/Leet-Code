class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        """
            Time: O(n + m)
            Space: O(n)
        """

        positions = {num: i for i, num in enumerate(nums)};

        for old, new in operations:
            idx = positions.pop(old);
            nums[idx] = new;
            positions[new] = idx;

        return nums;
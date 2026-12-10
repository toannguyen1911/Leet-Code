class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        """
            Time: O(n + m)
            Space: O(n)
        """
        

        """
        APPROACH 1: FORWARD PROCESSING
        Use when:
        - Need to simulate operations in order.
        - Need to update the original array.
        - m > n: more memory-efficient.
        """

        # positions = {num: i for i, num in enumerate(nums)};

        # for old, new in operations:
        #     idx = positions.pop(old);
        #     nums[idx] = new;
        #     positions[new] = idx;

        # return nums;

        """
        APPROACH 2: REVERSE PROCESSING
        Use when:
        - Only need the final result.
        - Can trace transformations backward.
        - n > m: more memory-efficient (auxiliary space)
        """
        final_values = {};

        for old, new in reversed(operations):
            final_values[old] = final_values.get(new, new);
        
        return [final_values.get(num, num) for num in nums];

        

        
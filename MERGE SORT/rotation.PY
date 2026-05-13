class Solution:
    def maxRotateFunction(self, nums):

        n = len(nums)

        total_sum = sum(nums)

        # F(0)
        current = 0
        for i in range(n):
            current += i * nums[i]

        maximum = current

        # Calculate next rotations
        for k in range(1, n):

            current = current + total_sum - n * nums[n - k]

            maximum = max(maximum, current)

        return maximum
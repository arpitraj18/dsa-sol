class Solution:
    def nextPermutation(self, nums):
        n = len(nums)
        idx = -1

        # 1. Find the rightmost ascent (pivot)
        for i in range(n - 2, -1, -1):
            if nums[i] < nums[i + 1]:
                idx = i
                break

        # If already at the last permutation, reverse to lowest order
        if idx == -1:
            nums.reverse()
            return

        # 2. Swap pivot with the smallest element greater than it on the right
        for i in range(n - 1, idx, -1):
            if nums[i] > nums[idx]:
                nums[i], nums[idx] = nums[idx], nums[i]
                break

        # 3. Reverse the suffix after the pivot
        left, right = idx + 1, n - 1
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1
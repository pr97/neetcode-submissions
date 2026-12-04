class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        n = len(nums)
        for i in range(n):
            if nums[i] < 0:
                nums[i] = 0
        for i in range(n):
            v = abs(nums[i])
            if v > 0 and v <= n:
                nums[v - 1] = -nums[v - 1] if nums[v - 1] > 0 else (-(n + 1) if nums[v - 1] == 0 else nums[v - 1])
        for i in range(n):
            if nums[i] >= 0:
                return i + 1
        return n + 1
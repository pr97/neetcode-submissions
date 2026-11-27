class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        i = j = -1
        k = 0
        while k < len(nums):
            # print(nums)
            # print(i, j, k)
            if nums[k] == 0:
                if k - j > 0:
                    nums[k] = 2
                if j - i > 0:
                    nums[j + 1] = 1
                nums[i + 1] = 0
                i += 1
                j += 1
                # print(nums)
            elif nums[k] == 1:
                if k - j > 0:
                    nums[k] = 2
                nums[j + 1] = 1
                j += 1
                # print(nums)
            else:
                pass # already 2
            
            # Incrementing current pointer by 1
            k += 1
        
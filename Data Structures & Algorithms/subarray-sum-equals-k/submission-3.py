class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # O(n^3)
        # res = 0
        # for sz in range(1, len(nums) + 1):
        #     for i in range(len(nums) - (sz - 1)):
        #         curr_sum = 0
        #         for j in range(i, i + sz):
        #             curr_sum += nums[j]
        #         # print(i, i + sz, "|", sz, "|", curr_sum)
        #         if curr_sum == k:
        #             res += 1
        # return res

        # O(n^2)
        # res = 0
        # for sz in range(1, len(nums) + 1):
        #     for i in range(len(nums) - (sz - 1)):
        #         if i == 0:
        #             curr_sum = 0
        #             for j in range(i, i + sz):
        #                 curr_sum += nums[j]
        #         else:
        #             curr_sum -= nums[i - 1]
        #             curr_sum += nums[i + sz - 1]
        #         # print(i, i + sz, "|", sz, "|", curr_sum)
        #         if curr_sum == k:
        #             res += 1
        # return res

        # # O(n^2) - Overall
        # res = 0
        # prefix_sum = [0] * len(nums)
        
        # # # O(n)
        # for i in range(len(prefix_sum)):
        #     if i == 0:
        #         prefix_sum[i] = nums[i]
        #     else:
        #         prefix_sum[i] = prefix_sum[i - 1] + nums[i]
        
        # # # O(n^2)
        # for sz in range(1, len(nums) + 1):
        #     for i in range(len(nums) - (sz - 1)):
        #         if i == 0:
        #             s = prefix_sum[i + sz - 1]
        #         else:
        #             s = prefix_sum[i + sz - 1] - prefix_sum[i - 1]
        #         if s == k:
        #             res += 1
        # return res

        # O(n)
        ctr = 0
        d = {0: 1}
        prefix = 0
        for i in range(len(nums)):
            prefix += nums[i]
            if prefix - k in d:
                ctr += d[prefix - k]
            
            if prefix in d:
                d[prefix] += 1
            else:
                d[prefix] = 1
        return ctr
            
        
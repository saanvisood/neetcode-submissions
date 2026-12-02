class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        best_len = 0

        for i in nums:
            if (i - 1) not in nums_set:
                curr_len = 0
                while (i + curr_len) in nums_set:
                    curr_len += 1
                best_len = max(best_len, curr_len)

        return best_len


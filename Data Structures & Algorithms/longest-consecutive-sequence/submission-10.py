class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        seen = set(nums)
        maxcon = 1
        for num in seen:
            if num - 1 not in seen:
                count = 1
                while num + count in seen:
                    count += 1
                maxcon = max(maxcon, count)
                
        return maxcon

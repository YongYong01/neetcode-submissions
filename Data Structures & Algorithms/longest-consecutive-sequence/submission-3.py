class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        maxcon = 0
        for num in seen:
            if num - 1 not in seen:
                cons = 1
                while num + cons in seen:
                    cons += 1
                maxcon = max(maxcon, cons)
        return maxcon
        
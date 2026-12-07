class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        nums.sort()
        sortnums = sorted(nums)
        maxcons = 1
        cons = 1
        for i, num in enumerate(sortnums[:-1]):
            if num == sortnums[i + 1]:
                continue

            if (num + 1) == sortnums[i + 1]:
                cons += 1
                maxcons = max(maxcons, cons)
            else:
                cons = 1
        return maxcons 
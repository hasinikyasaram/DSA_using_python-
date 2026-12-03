class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        result = []
        tot = 0

        for num in nums:
            tot += num
            result.append(tot)
        return result
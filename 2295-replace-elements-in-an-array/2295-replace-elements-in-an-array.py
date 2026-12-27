class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        d={}
        for i in range(len(nums)):
            d[nums[i]] = i
        for a, b in operations:
            i=d.pop(a)
            d[b]=i
        for num, i in d.items():
            nums[i] = num
        return nums
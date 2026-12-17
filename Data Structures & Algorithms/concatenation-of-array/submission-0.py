class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        n =  2 * len(nums)
        nums2 = [0] * (n)
        for i in range (0, n):
            nums2[i] = nums[i % len(nums)]
        return nums2
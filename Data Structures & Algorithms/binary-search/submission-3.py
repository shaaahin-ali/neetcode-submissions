class Solution:
    def search(self, nums: List[int], target: int) -> int:
        s=len(nums)
        left = 0
        right = s-1

        for i in range(s):
            if nums[i] == target:
                return i
            mid = (left +right)//2
            if target > nums[mid]:
                left = mid
                continue
            else:
                right =  mid -1
                continue

        return -1

        
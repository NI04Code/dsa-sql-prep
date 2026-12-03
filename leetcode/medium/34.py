# https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array
class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        def bound(isFirst):
            left, right = 0, len(nums)-1
            bound = -1
            while left <= right:
                mid = left + (right - left) // 2
                if target == nums[mid]:
                    bound = mid
                    if isFirst:
                        right = mid-1
                    else:
                        left = mid+1
                elif nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1

            return bound
        
        first = bound(True)
        if first == -1:
            return [-1, -1]

        last = bound(False)
        return [first, last]
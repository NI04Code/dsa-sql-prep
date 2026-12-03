# https://leetcode.com/problems/4sum
class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:
        nums.sort()
        n = len(nums)
        result = set()
        for i in range(n-3):
            for j in range(i+1, n-2):
                left = j+1; right = n-1
                while left < right:
                    fourSum = nums[i] + nums[j] + nums[left] + nums[right]
                    if fourSum < target:
                        left += 1
                    elif fourSum > target:
                        right -= 1
                    else:
                        result.add((nums[i], nums[j], nums[left], nums[right]))
                        left += 1
                        right -= 1

                        
        return [list(tpl) for tpl in result]
        
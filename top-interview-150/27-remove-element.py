from typing import List

class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        k = 0
        pointer = 0

        while pointer < len(nums):
            if nums[pointer] == val:
                k += 1
                pointer += 1
                continue

            nums[pointer - k] = nums[pointer]
            pointer += 1

        return len(nums) - k

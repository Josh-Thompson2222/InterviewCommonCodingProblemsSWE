#Contains Duplicates

# Given an integer array nums, return true if any value appears more than once in the array, otherwise return false.

from typing import List

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):   # only look at numbers AFTER i
                if nums[i] == nums[j]:
                    return True                 # found a match, stop early
        return False                            # checked every pair, no match


# Alternate Solution:

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums.sort()                             # [1, 2, 1] becomes [1, 1, 2]
        for i in range(1, len(nums)):           # start at 1 so there's a "previous"
            if nums[i] == nums[i - 1]:
                return True
        return False



# Alternate Solution:

class Solution:

  def hasDuplicate(self, nums: List[int]) -> bool:
    seen = set()
    for num in nums:
      if num in seen:
        return True
      seen.add(num)
    return False

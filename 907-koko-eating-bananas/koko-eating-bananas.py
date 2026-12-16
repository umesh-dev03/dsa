import math


class Solution:

  def minEatingSpeed(self, piles: list[int], hr: int) -> int:
    l = 1
    h = max(piles)

    while l <= h:
      mid = (l + h) // 2
      if self.calculate_speed(piles, mid) <= hr:
        h = mid - 1
      else:
        l = mid + 1

   
    return l

  
  def calculate_speed(self, nums: list[int], h: int) -> int:
    total = 0
    for i in range(len(nums)):
      total += math.ceil(nums[i] / h)  
    return total

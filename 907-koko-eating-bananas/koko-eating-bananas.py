from typing import List


class Solution:

  def minEatingSpeed(self, piles: List[int], h: int) -> int:
    # Step A: Define the search space for possible speeds (k)
    left = 1
    right = max(piles)

    # Step C: Narrow down the search space until left and right meet
    while left < right:
      mid = left + (right - left) // 2

      # Calculate total hours needed if Koko eats at speed `mid`
      hours_needed = 0
      for pile in piles:
        # Ceiling division: rounds up pile / mid
        hours_needed += (pile + mid - 1) // mid

      # Step B: Check if `mid` is fast enough
      if hours_needed <= h:
        # `mid` works! Keep it as a candidate and search slower speeds
        right = mid
      else:
        # `mid` is too slow! Discard `mid` and search faster speeds
        left = mid + 1

    # When left == right, we have found the minimum valid speed
    return left

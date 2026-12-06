from typing import List

class Solution:
    """
    Finds the minimum candies needed so every child
    satisfies both adjacent rating rules.
    """
    def candy(self, ratings: List[int]) -> int:
        n = len(ratings)

        # Each child must receive at least one candy.
        candies = [1] * n

        for i in range(1, n):
            # If the current child has a higher rating
            # than the left child, they need more candies.
            if ratings[i] > ratings[i - 1]:
                candies[i] = candies[i - 1] + 1

        for i in range(n - 2, -1, -1):
            # If the current child has a higher rating
            # than the right child, the right-side rule
            # must also be satisfied.
            if ratings[i] > ratings[i + 1]:
                candies[i] = max(candies[i], candies[i + 1] + 1)

        return sum(candies)

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        s = 1
        e = max(piles)
        while s <= e:
            mid = (s + e) // 2
            total = 0
            for i in piles:
                total += (i + mid - 1) // mid
            if total <= h:
                ans = mid
                e = mid - 1
            else:
                s = mid + 1
        return ans
        
class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        s, e = max(max(weights), sum(weights) // days), sum(weights)
        def can_ship_with_capacity(capacity):
            days_taken = 0
            shipping = 0
            for w in weights:
                if shipping + w > capacity:
                    days_taken += 1
                    shipping = 0
                    if days_taken > days:
                        break
                shipping += w
            if shipping > 0:
                days_taken += 1
            return days_taken <= days
        while s < e:
            mid = (s + e) // 2
            if can_ship_with_capacity(mid):
                e = mid
            else:
                s = mid + 1
        return s

class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        s, e = max(weights), sum(weights)
        def can_ship_with_capacity(capacity):
            days_taken = 0
            i = 0
            shipping = 0
            while i < len(weights):
                if shipping + weights[i] <= capacity:
                    shipping += weights[i]
                    
                else:
                    days_taken += 1
                    shipping = weights[i]
                i += 1
                if days_taken > days:
                    return False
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

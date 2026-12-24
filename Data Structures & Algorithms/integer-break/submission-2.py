class Solution:
    def integerBreak(self, n: int) -> int:
        from functools import cache
        @cache
        def break_integer_for_max_product(n):
            if n <= 1:
                return 1
            x = 1
            products = []
            while x <= n:
                p = x * break_integer_for_max_product(n - x)
                products.append(p)
                x += 1
            return max(products)
        P = 1
        for x in range(1, n):
            P = max(P, x * break_integer_for_max_product(n - x))
        return P

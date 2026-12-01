class Solution:
    def fib(self, n: int) -> int:
        
        if n == 0:
            return 0

        a = 0
        b = 1

        for i in range(n-1):
            next_num = a + b
            a = b
            b = next_num

        return b
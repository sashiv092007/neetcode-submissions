class Solution:
    def mySqrt(self, x: int) -> int:
        if x == 0:
            return 0
        guess = x
        for i in range(1, 50):
            guess = (guess + x / guess) / 2.0
        return int(guess)       
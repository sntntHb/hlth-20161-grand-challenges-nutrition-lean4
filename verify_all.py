import random
from fractions import Fraction
rng = random.Random(20161)
for _ in range(5000):
    D = Fraction(rng.randint(100, 5000), 1); f0 = Fraction(rng.randint(10, 50), 100); f1 = f0 + Fraction(rng.randint(1, 49), 100)
    assert D * (1 - f0) - D * (1 - f1) == D * (f1 - f0) > 0
    B = Fraction(rng.randint(1000, 10000), 1); p1 = Fraction(rng.randint(10, 60), 1); p0 = p1 + Fraction(rng.randint(10, 150), 1)
    assert B / p1 - B / p0 == (B * (p0 - p1)) / (p0 * p1) > 0
assert Fraction(4000, 40) - Fraction(4000, 100) == 60
print("HLTH-20161 VERIFY_ALL_PASS (5000 trials)")

import random

n_samples = 500_000_000
inside = 0

for _ in range(n_samples):
    x = random.random()
    y = random.random()
    if x**2 + y**2 <= 1:
        inside += 1

print(4 * inside / n_samples)


import numpy as np

n_samples = 50_000_000

rng = np.random.default_rng()

x = rng.random(n_samples, dtype=np.float32)
y = rng.random(n_samples, dtype=np.float32)

inside = np.sum(x**2 + y**2 <= 1.0)

print(4 * inside / n_samples)


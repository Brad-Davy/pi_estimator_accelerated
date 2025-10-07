import numpy as np

rng = np.random.default_rng()
inside = 0
processed = 0
n_samples = 500_000_000
chunk_size = 10_000_000

while processed < n_samples:
    chunk = min(chunk_size, n_samples - processed)
    x = rng.random(chunk, dtype=np.float32)
    y = rng.random(chunk, dtype=np.float32)
    inside += np.sum(x**2 + y**2 <= 1.0)
    processed += chunk

print(4 * inside / n_samples)


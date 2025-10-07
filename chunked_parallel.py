from mpi4py import MPI
import numpy as np

comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()

n = 500_000_000
batch_size = n // size
chunk_size = 10_000_000

rng = np.random.default_rng(seed=rank)
inside = 0
done = 0

while done < batch_size:
    chunk = min(chunk_size, batch_size - done)
    x = rng.random(chunk, dtype=np.float32)
    y = rng.random(chunk, dtype=np.float32)
    inside += np.sum(x**2 + y**2 <= 1.0)
    done += chunk

total_inside = comm.reduce(inside, op=MPI.SUM, root=0)

if rank == 0:
    pi_estimate = 4 * total_inside / n
    print(f"Estimated π: {pi_estimate}")


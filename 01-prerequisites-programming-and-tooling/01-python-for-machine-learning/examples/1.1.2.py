import cProfile
import numpy as np
from joblib import Parallel, delayed

def double(value):
    return value * 2

def main():
    counts = np.array([1, 2, 3, 4], dtype=np.float32)
    doubled = counts * 2
    print(doubled.astype(int).tolist())
    print(int(doubled.sum()), counts.nbytes)
    low = np.float32(100_000_000) + np.float32(1)
    high = np.float64(100_000_000) + np.float64(1)
    print(int(low), int(high))
    print(counts.flags.c_contiguous)
    profiler = cProfile.Profile()
    profiler.runcall(double, 4)
    print("profile captured", len(profiler.getstats()) > 0)
    print(Parallel(n_jobs=2, prefer="threads")(delayed(double)(x) for x in [1, 2, 3, 4]))

if __name__ == "__main__":
    main()

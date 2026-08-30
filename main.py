import ctypes, time, math, matplotlib.pyplot as plt

c_path = "./primes.dll"
primes_c = ctypes.CDLL(c_path)

primes_c.count_primes.argtypes = [ctypes.c_int]
primes_c.count_primes.restype = ctypes.c_int

primes_c.set_num_threads.argtypes = [ctypes.c_int]
primes_c.set_num_threads.restype = None

primes_c.get_max_threads.argtypes = []
primes_c.get_max_threads.restype = ctypes.c_int


def calling_c(param: int, threads: int) -> int:
    primes_c.set_num_threads(threads)
    return primes_c.count_primes(param)


def calling_p(param: int) -> int:
    if param <= 2:
        return 0
    count = 1
    for i in range(3, param, 2):
        is_prime = 1
        for j in range(3, int(math.isqrt(i)) + 1):
            if i % j == 0:
                is_prime = 0
                break
        if is_prime == 1:
            count += 1
    return count


def timer(function, *args) -> tuple[float, int]:
    start = time.perf_counter()
    result = function(*args)
    elapsed = time.perf_counter() - start
    return elapsed, result


if __name__ == "__main__":
    limit = 10_000_000
    thread_counts = [1, 2, 4, 8, 16, 32]

    measured_speedups = []
    baseline = None
    for threads in thread_counts:
        elapsed, result = timer(calling_c, limit, threads)
        baseline = elapsed if baseline is None else baseline
        speedup = baseline / elapsed
        measured_speedups.append(speedup)
        print(f"threads={threads:>2}  time={elapsed:.4f}s  result={result}  speedup={speedup:.2f}x")

    plt.plot(thread_counts, measured_speedups, marker='o', label="Measured")
    plt.plot(thread_counts, thread_counts, linestyle='--', label="Ideal (linear)")
    plt.xlabel("Threads")
    plt.ylabel("Speedup vs 1 thread")
    plt.title("OpenMP scaling: count_primes(10,000,000)")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.savefig("scaling.png", dpi=150, bbox_inches='tight')
# primes-in-c

A C-accelerated prime counter, orchestrated from Python — built to learn the
compile-to-shared-library, call-from-Python pattern, then extended into a
parallel scaling study with OpenMP.

## What it does
`count_primes(limit)` counts primes strictly below `limit`. The computation
runs in C (compiled to `primes.dll`); Python loads it via `ctypes`, calls it,
and orchestrates timing and benchmarking around it.

## Results
Single-threaded C alone is already **~82x faster** than an equivalent pure
Python implementation. With OpenMP parallelism across 8 threads, that grows
to **~403x** (0.55s vs 221s, counting primes below ten million).

![Scaling chart](scaling.png)

Speedup levels off well short of linear — 91% efficiency at 2 threads,
dropping to 61% at 8 — consistent with Amdahl's Law and, likely, 4
physical cores shared via hyperthreading past that point.

## Notable bugs found and fixed along the way
- **Off-by-one on the sqrt boundary**: an early version failed to catch
  perfect-square composites like 9 due to an incorrect inner-loop bound.
- **A race condition**: naively parallelizing the counting loop with
  `#pragma omp parallel for` corrupted the result via lost updates on a
  shared, unprotected accumulator — fixed with `reduction(+:count)`.
- **Load imbalance**: default OpenMP scheduling handed one thread almost
  entirely cheap small numbers and another almost entirely expensive large
  ones — a 2.8x imbalance in measured workload. `schedule(static, 1)`
  (round-robin instead of contiguous blocks) brought that down to
  effectively perfect balance.

## Building and running
```powershell
gcc -shared -static -fopenmp -o primes.dll native/primes.c
python main.py
```

## What this was for
A first project in bridging compiled and interpreted languages, and an
introduction to shared-memory parallelism — race conditions, reductions,
scheduling — as groundwork for high-performance and research computing.
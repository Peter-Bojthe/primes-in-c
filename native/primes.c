#include <stdio.h>
#include <omp.h>

__declspec(dllexport) void set_num_threads(int n) {
    omp_set_num_threads(n);
}

__declspec(dllexport) int get_max_threads(void) {
    return omp_get_max_threads();
}

__declspec(dllexport) int count_primes(int limit) {
    if (limit <= 2) {
        return 0;
    }
    int count = 1;
    #pragma omp parallel for reduction(+:count) schedule(static, 1)
    for (int i = 3; i < limit; i += 2) {
        int is_prime = 1;
        for (int j = 3; j * j <= i; j++) {
            if (i % j == 0) {
                is_prime = 0;
                break;
            }
        }
        if (is_prime == 1) {
            count += 1;
        }
    }
    return count;
}
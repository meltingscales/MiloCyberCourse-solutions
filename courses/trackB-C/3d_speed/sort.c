/* 3d: why people use C: speed.
 *
 * Generate N pseudo-random numbers, sort them, and print ONE line exactly like sort.py does:
 *     n=<N> min=<smallest> median=<a[N/2] after sorting> max=<largest> checksum=<see below>
 *
 * checksum = sum over i of (i+1) * a[i]  (a sorted, i from 0), taken modulo 1000000007.
 * Use unsigned long long for the checksum and apply % 1000000007 as you go, so it never overflows.
 *
 *     gcc -O2 -Wall -std=c11 sort.c -o sort && time ./sort 1000000
 *     time python sort.py 1000000
 *     time python sort.py 1000000 --pure
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

static int compare_ints(const void *a, const void *b) {
    int x = *(const int *)a, y = *(const int *)b;
    return (x > y) - (x < y);
}

int main(int argc, char **argv) {
    int n = argc > 1 ? atoi(argv[1]) : 1000000;
    if (n <= 0) {
        fprintf(stderr, "usage: %s N\n", argv[0]);
        return 1;
    }
    int *a = malloc((size_t)n * sizeof *a);
    if (a == NULL) return 1;

    /* given: the same generator as sort.py */
    uint64_t x = 42;
    for (int i = 0; i < n; i++) {
        x = (1103515245ULL * x + 12345ULL) % 2147483648ULL;
        a[i] = (int)(x % 1000000ULL);
    }

    qsort(a, (size_t)n, sizeof *a, compare_ints);

    unsigned long long checksum = 0;
    for (int i = 0; i < n; i++) {
        checksum = (checksum + (unsigned long long)(i + 1) * (unsigned long long)a[i]) % 1000000007ULL;
    }
    printf("n=%d min=%d median=%d max=%d checksum=%llu\n", n, a[0], a[n / 2], a[n - 1], checksum);

    free(a);
    return 0;
}

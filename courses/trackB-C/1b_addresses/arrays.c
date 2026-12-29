/* B1b: three functions that work with addresses.
 *
 * main() is finished. It puts up to 10 numbers into an array, and calls your functions:
 *
 *     ./arrays 5 8 13 21
 *     sum: 47
 *     ends swapped: 21 8 13 5
 *     then reversed: 5 13 8 21
 *
 * Build and run it in this folder. The long option makes the program stop when it leaves the array:
 *     gcc -Wall -std=c11 -g -fsanitize=address arrays.c -o arrays && ./arrays 5 8 13 21
 */
#include <stdio.h>
#include <stdlib.h>

#define MAX 10

/* Add up the n numbers that start at the address `a`. */
int sum(const int *a, int n) {
    int total = 0;
    for (int i = 0; i < n; i++) {
        total = total + a[i];
    }
    return total;
}

/* x and y are addresses. Exchange the two numbers that are stored there. */
void swap(int *x, int *y) {
    int old = *x;
    *x = *y;
    *y = old;
}

/* Turn the order of the n numbers around, in the array itself. swap() can help. */
void reverse(int *a, int n) {
    for (int i = 0; i < n / 2; i++) {
        swap(&a[i], &a[n - 1 - i]);
    }
}

void print_all(const char *label, const int *a, int n) {
    printf("%s:", label);
    for (int i = 0; i < n; i++) {
        printf(" %d", a[i]);
    }
    printf("\n");
}

int main(int argc, char **argv) {
    int numbers[MAX];
    int n = argc - 1;
    if (n < 1 || n > MAX) {
        printf("usage: ./arrays NUMBER ... (1 to %d numbers)\n", MAX);
        return 1;
    }
    for (int i = 0; i < n; i++) {
        numbers[i] = atoi(argv[i + 1]);
    }
    printf("sum: %d\n", sum(numbers, n));
    swap(&numbers[0], &numbers[n - 1]);
    print_all("ends swapped", numbers, n);
    reverse(numbers, n);
    print_all("then reversed", numbers, n);
    return 0;
}

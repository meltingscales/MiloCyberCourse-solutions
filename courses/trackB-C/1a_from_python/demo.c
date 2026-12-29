/* Demo for B1a: a function, an if, and two loops. */
#include <stdio.h>

int is_even(int n) {
    return n % 2 == 0;      /* 1 when it's true, 0 when it isn't */
}

int main(void) {
    int total = 0;

    for (int i = 1; i <= 4; i++) {
        total = total + i;
        if (is_even(i)) {
            printf("%d is even\n", i);
        } else {
            printf("%d is odd\n", i);
        }
    }
    printf("total: %d\n", total);

    int n = 100;
    int rounds = 0;
    while (n > 1) {
        n = n / 2;          /* whole numbers only: 25 / 2 is 12 */
        rounds++;
    }
    printf("100 can be halved %d times\n", rounds);
    return 0;
}

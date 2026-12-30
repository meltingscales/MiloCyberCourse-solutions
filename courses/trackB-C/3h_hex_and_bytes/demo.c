/* Demo for B3h: numbers in hex, then the four bytes of an int in memory. */
#include <stdio.h>

int main(void) {
    int numbers[3] = {10, 171, 4096};
    printf("decimal  hex   two digits\n");
    for (int i = 0; i < 3; i++) {
        int n = numbers[i];
        printf("%7d  %-4x  %02x\n", n, n, n);
    }

    int value = 1000;                 /* 1000 is 0x3e8 */
    unsigned char *byte = (unsigned char *)&value;
    printf("the four bytes of %d (0x%x):", value, value);
    for (int i = 0; i < 4; i++) {
        printf(" %02x", byte[i]);
    }
    printf("\n");
    return 0;
}

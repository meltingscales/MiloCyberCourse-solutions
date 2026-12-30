/* B3h: the bytes of a number.
 *
 * The program gets one or more whole numbers on the command line, and prints one line for each:
 *
 *     ./hex_bytes 443
 *     443: 0x000001bb  bytes bb 01 00 00  (low bb, high 00)
 *
 * The line has, in this order:
 *   - the number in decimal, then ": "
 *   - "0x" and the number in hex with exactly 8 digits (use %08x on (unsigned int)n)
 *   - "  bytes " and the four bytes of the number, lowest first, each as two hex digits, separated by one space
 *   - "  (low XX, high YY)", where XX is byte 0 and YY is byte 3
 *
 * Build and run it in this folder:
 *     gcc -Wall -std=c11 hex_bytes.c -o hex_bytes && ./hex_bytes 443 0 255
 */
#include <stdio.h>
#include <stdlib.h>

/* Print the four bytes of n, lowest byte first, each as two hex digits (%02x),
 * with ONE space between them and NO space at the start or the end, and NO newline.
 * For 443 this prints exactly:  bb 01 00 00
 * Read the bytes with   unsigned char *b = (unsigned char *)&n;   then b[0] is the lowest. */
void print_bytes(int n) {
    unsigned char *b = (unsigned char *)&n;
    for (int i = 0; i < 4; i++) {
        printf("%02x", b[i]);
        if (i < 3) {
            printf(" ");
        }
    }
}

/* Return byte number i of n (0 is the lowest byte, 3 is the highest).
 * For n = 443, nth_byte(n, 0) is 0xbb (187) and nth_byte(n, 3) is 0. */
int nth_byte(int n, int i) {
    unsigned char *b = (unsigned char *)&n;
    return b[i];
}

int main(int argc, char **argv) {
    if (argc < 2) {
        printf("usage: ./hex_bytes N ...\n");
        return 1;
    }
    for (int k = 1; k < argc; k++) {
        int n = atoi(argv[k]);          /* atoi turns the text "443" into the number 443 */
        printf("%d: 0x%08x  bytes ", n, (unsigned int)n);
        print_bytes(n);
        printf("  (low %02x, high %02x)\n", nth_byte(n, 0), nth_byte(n, 3));
    }
    return 0;
}

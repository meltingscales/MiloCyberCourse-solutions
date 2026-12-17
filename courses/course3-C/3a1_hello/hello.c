/* 3a-1: hello world + printf format specifiers.
 *
 * Build and run (Linux / macOS / WSL):
 *     gcc -Wall -std=c11 hello.c -o hello && ./hello
 *
 * Your program must print EXACTLY these lines, using the variables below
 * (don't just type "42" into the string; use %d with n, and so on):
 *
 *     Hello, World!
 *     int: 42
 *     padded int: [   42]
 *     float: 3.14
 *     char: A
 *     string: cyber
 *     hex: ff
 *     HEX with 0x: 0xFF
 *     percent sign: 100%
 *
 * Reference for format specifiers: https://cplusplus.com/reference/cstdio/printf/
 */
#include <stdio.h>

int main(void) {
    int n = 42;
    double pi = 3.14159;
    char c = 'A';
    const char *s = "cyber";
    int h = 255;
    int full = 100;

    printf("Hello, World!\n");
    printf("int: %d\n", n);
    printf("padded int: [%5d]\n", n);
    printf("float: %.2f\n", pi);
    printf("char: %c\n", c);
    printf("string: %s\n", s);
    printf("hex: %x\n", h);
    printf("HEX with 0x: 0x%X\n", h);
    printf("percent sign: %d%%\n", full);

    return 0;
}

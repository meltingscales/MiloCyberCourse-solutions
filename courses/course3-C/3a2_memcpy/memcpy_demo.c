/* 3a+2: memcpy, strcpy and the null byte. This one is a FREEBIE: read it, run it, understand it.
 *
 * C strings are just bytes in memory that END at the first 0 byte ('\0', the "null terminator").
 * There is no length stored anywhere. strcpy/strlen/printf("%s") keep going until they hit a '\0'.
 * memcpy is different: it copies exactly the number of bytes you tell it, '\0' or not.
 *
 *     gcc -Wall -std=c11 memcpy_demo.c -o memcpy_demo && ./memcpy_demo
 */
#include <stdio.h>
#include <string.h>

static void show(const char *label, const char *buf, size_t n) {
    printf("%-22s", label);
    for (size_t i = 0; i < n; i++) {
        if (buf[i] == '\0') printf(" \\0");
        else printf("  %c", buf[i]);
    }
    printf("   | hex:");
    for (size_t i = 0; i < n; i++) printf(" %02x", (unsigned char)buf[i]);
    printf("\n");
}

int main(void) {
    char src[] = "Milo";              /* 5 bytes: M i l o \0 */
    char dst[8];

    printf("sizeof(src) = %zu, strlen(src) = %zu  <- the difference is the \\0\n", sizeof src, strlen(src));

    memset(dst, 'X', sizeof dst);
    show("dst before memcpy:", dst, sizeof dst);
    memcpy(dst, src, sizeof src);     /* copies all 5 bytes, including the \0 */
    show("dst after memcpy:", dst, sizeof dst);
    printf("printf %%s sees: \"%s\"  (stops at the first \\0)\n", dst);

    memset(dst, 'X', sizeof dst);
    memcpy(dst, src, strlen(src));    /* copies only 4 bytes: NO \0! */
    show("memcpy without \\0:", dst, sizeof dst);
    printf("printf %%.8s sees: \"%.8s\"  (no \\0, so without the .8 limit it would read past the end)\n", dst);

    memset(dst, 'X', sizeof dst);
    strcpy(dst, "Hi");                /* strcpy copies up to and including the \0 */
    show("after strcpy \"Hi\":", dst, sizeof dst);
    return 0;
}

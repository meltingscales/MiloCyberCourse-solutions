/* 3c part 2: FIX the bug. A copy of vuln.c for you to repair.
 * Rule: copy AT MOST sizeof(s.name) - 1 bytes, so there is always room for the \0.
 * Longer names get cut off. Everything else stays exactly the same.
 *
 *     gcc -std=c11 -O0 -fno-stack-protector -U_FORTIFY_SOURCE vuln_fixed.c -o vuln_fixed
 *     ./vuln_fixed                            # type a name
 *     python3 payload.py | ./vuln_fixed       # send your exploit bytes
 */
#define _POSIX_C_SOURCE 200809L
#include <stdio.h>
#include <string.h>
#include <unistd.h>

struct session {
    char name[16];          /* bytes 0..15  */
    unsigned int is_admin;  /* bytes 16..19 : 4-byte int, stored LITTLE-ENDIAN on x86/ARM */
    char motd[48];          /* bytes 20..67 */
};

static struct session s = { "", 0, "Have a nice day." };

int main(void) {
    unsigned char buf[64];
    printf("Enter your name: ");
    fflush(stdout);
    ssize_t n = read(0, buf, sizeof buf);
    if (n <= 0) return 1;

    if ((size_t)n > sizeof s.name - 1) {
        n = (ssize_t)(sizeof s.name - 1);
    }
    memcpy(s.name, buf, (size_t)n);
    s.name[strcspn(s.name, "\n")] = '\0';

    printf("Welcome, %.16s\n", s.name);
    if (s.is_admin == 0x1337) {
        puts("ACCESS GRANTED: welcome to the admin panel");
    } else if (s.is_admin != 0) {
        printf("ACCESS DENIED (is_admin is 0x%x... close! it needs to be 0x1337)\n", s.is_admin);
    } else {
        puts("ACCESS DENIED");
    }
    printf("Message of the day: %s\n", s.motd);
    return 0;
}

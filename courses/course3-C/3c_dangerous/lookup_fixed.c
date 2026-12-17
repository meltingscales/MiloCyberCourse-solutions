/* 3c part 4: FIX the command injection. A copy of lookup.c for you to repair.
 *
 * Rule: before building the command, check every character of `name`.
 * If any character is NOT a letter (a-z, A-Z) or a space, print exactly
 *     Invalid name
 * and return 1. Otherwise behave exactly like lookup.c.
 * (Allowlisting the characters you expect is much safer than trying to block the "bad" ones.)
 *
 *     gcc -std=c11 -Wall lookup_fixed.c -o lookup_fixed
 */
#define _POSIX_C_SOURCE 200809L
#include <ctype.h>
#include <stdio.h>
#include <string.h>

int main(void) {
    char name[64];
    char cmd[256];
    char line[256];

    printf("Look up who? ");
    fflush(stdout);
    if (fgets(name, sizeof name, stdin) == NULL) return 1;
    name[strcspn(name, "\n")] = '\0';

    for (size_t i = 0; name[i] != '\0'; i++) {
        if (!isalpha((unsigned char)name[i]) && name[i] != ' ') {
            puts("Invalid name");
            return 1;
        }
    }

    snprintf(cmd, sizeof cmd, "grep -i '%s' phonebook.txt", name);

    FILE *p = popen(cmd, "r");
    if (p == NULL) return 1;
    int found = 0;
    while (fgets(line, sizeof line, p) != NULL) {
        printf("%s", line);
        found++;
    }
    pclose(p);
    if (!found) puts("No results");
    return 0;
}

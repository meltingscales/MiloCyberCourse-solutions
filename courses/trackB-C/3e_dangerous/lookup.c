/* 3e: DO NOT EDIT. A phone book lookup that passes your input to a shell. What could go wrong?
 *
 *     gcc -std=c11 -Wall lookup.c -o lookup
 *     ./lookup                    # try: Alice
 *     python3 injection.py | ./lookup
 */
#define _POSIX_C_SOURCE 200809L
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

    /* BUG: user input is pasted straight into a shell command line. */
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

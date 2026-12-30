/* Demo for B3j: the same unchecked copy as B3e, so you can turn the guard on and off.
 *
 * Normal use:
 *     gcc -std=c11 -O0 -fstack-protector-all demo.c -o demo && ./demo Milo
 * prints a greeting and "still running".
 *
 * The lesson shows what happens with a name that is too long, with the guard on and off.
 */
#include <stdio.h>
#include <string.h>

void greet(const char *who) {
    char name[12];
    strcpy(name, who);        /* no length check: the bug from B3e */
    printf("Hello, %s!\n", name);
}

int main(int argc, char **argv) {
    const char *who = (argc > 1) ? argv[1] : "world";
    greet(who);
    printf("still running\n");
    return 0;
}

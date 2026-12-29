/* Demo for B3e: a train ticket with a missing length check.
 *
 *     gcc -std=c11 -O0 -fno-stack-protector -U_FORTIFY_SOURCE demo.c -o demo
 *     ./demo
 */
#include <stdio.h>
#include <string.h>

struct ticket {
    char seat[8];       /* bytes 0 to 7 */
    char travel_class;  /* byte 8 */
    char note[24];      /* bytes 9 to 32 */
};

static struct ticket t = { "", '2', "window" };

int main(void) {
    char line[24];
    printf("Which seat? ");
    fflush(stdout);
    if (fgets(line, sizeof line, stdin) == NULL) return 1;
    line[strcspn(line, "\n")] = '\0';

    memcpy(t.seat, line, strlen(line));     /* BUG: nobody checks that it fits into 8 bytes */

    printf("seat: %.8s\nclass: %c\n", t.seat, t.travel_class);
    return 0;
}

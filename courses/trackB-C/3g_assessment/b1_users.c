/* B3g, version B, part 1: a list of users with their failed logins.
 *
 *     ./b1_users ada 5 ben 0 cleo 3
 *     ada: 5
 *     ben: 0
 *     cleo: 3
 *     locked: 2
 *     after the reset: ada 0
 *
 * Build and run it in this folder:
 *     gcc -Wall -std=c11 -g -fsanitize=address b1_users.c -o b1_users && ./b1_users ada 5 ben 0
 */
#include <stdio.h>
#include <stdlib.h>

/* struct User with two fields: name (room for 12 chars, the \0 included), and failed (an int). */
struct User {
    char name[12];
    int failed;
};

/* Fill in a struct User, and return it. A name that's too long is cut to 11 letters. */
struct User make_user(const char *name, int failed) {
    struct User u;
    snprintf(u.name, sizeof u.name, "%s", name);
    u.failed = failed;
    return u;
}

/* How many of the `count` users have 3 or more failed logins? */
int count_locked(const struct User *users, int count) {
    int locked = 0;
    for (int i = 0; i < count; i++) {
        if (users[i].failed >= 3) {
            locked++;
        }
    }
    return locked;
}

/* Set the failed logins of this one user to 0. */
void reset(struct User *user) {
    user->failed = 0;
}

int main(int argc, char **argv) {
    int count = (argc - 1) / 2;
    if (count == 0) {
        printf("usage: ./b1_users NAME FAILED ...\n");
        return 1;
    }
    /* Get memory for `count` users, and check that you got it. */
    struct User *users = malloc(count * sizeof *users);
    if (users == NULL) {
        return 1;
    }

    for (int i = 0; i < count; i++) {
        users[i] = make_user(argv[1 + 2 * i], atoi(argv[2 + 2 * i]));
        printf("%s: %d\n", users[i].name, users[i].failed);
    }
    printf("locked: %d\n", count_locked(users, count));
    reset(&users[0]);
    printf("after the reset: %s %d\n", users[0].name, users[0].failed);

    /* Give the memory back. */
    free(users);
    return 0;
}

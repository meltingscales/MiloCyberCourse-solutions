/* B3g, version A, part 1: a list of computers with their open ports.
 *
 *     ./a1_hosts web-01 3 printer 9 laptop 0
 *     web-01: 3
 *     printer: 9
 *     laptop: 0
 *     total: 12
 *     most open: printer
 *
 * Build and run it in this folder:
 *     gcc -Wall -std=c11 -g -fsanitize=address a1_hosts.c -o a1_hosts && ./a1_hosts web-01 3 printer 9
 */
#include <stdio.h>
#include <stdlib.h>

/* struct Host with two fields: name (room for 16 chars, the \0 included), and open_ports (an int). */
struct Host {
    char name[16];
    int open_ports;
};

/* Fill in a struct Host, and return it. A name that's too long is cut to 15 letters. */
struct Host make_host(const char *name, int open_ports) {
    struct Host h;
    snprintf(h.name, sizeof h.name, "%s", name);
    h.open_ports = open_ports;
    return h;
}

/* All open ports of `count` hosts together. */
int total_ports(const struct Host *hosts, int count) {
    int total = 0;
    for (int i = 0; i < count; i++) {
        total += hosts[i].open_ports;
    }
    return total;
}

/* The ADDRESS of the host with the most open ports. If two have the same number, the first of them.
 * count is always 1 or more. */
const struct Host *most_open(const struct Host *hosts, int count) {
    const struct Host *best = &hosts[0];
    for (int i = 1; i < count; i++) {
        if (hosts[i].open_ports > best->open_ports) {
            best = &hosts[i];
        }
    }
    return best;
}

int main(int argc, char **argv) {
    int count = (argc - 1) / 2;
    if (count == 0) {
        printf("usage: ./a1_hosts NAME PORTS ...\n");
        return 1;
    }
    /* Get memory for `count` hosts, and check that you got it. */
    struct Host *hosts = malloc(count * sizeof *hosts);
    if (hosts == NULL) {
        return 1;
    }

    for (int i = 0; i < count; i++) {
        hosts[i] = make_host(argv[1 + 2 * i], atoi(argv[2 + 2 * i]));
        printf("%s: %d\n", hosts[i].name, hosts[i].open_ports);
    }
    printf("total: %d\n", total_ports(hosts, count));
    printf("most open: %s\n", most_open(hosts, count)->name);

    /* Give the memory back. */
    free(hosts);
    return 0;
}

/* Demo for B3f: a struct, a copy of it, and a pointer to it. */
#include <stdio.h>

struct Packet {
    int id;
    int size;
    char kind[8];
};

struct Packet make_packet(int id, int size, const char *kind) {
    struct Packet p;
    p.id = id;
    p.size = size;
    snprintf(p.kind, sizeof p.kind, "%s", kind);    /* never writes more than 8 bytes, the \0 included */
    return p;
}

void grow(struct Packet *p) {
    p->size = p->size + 100;
}

int main(void) {
    struct Packet first = make_packet(1, 60, "DNS");
    struct Packet copy = first;                     /* a second packet with the same values */

    grow(&first);
    printf("first: %d bytes, copy: %d bytes\n", first.size, copy.size);
    printf("a packet needs %zu bytes\n", sizeof(struct Packet));

    struct Packet long_name = make_packet(2, 1500, "broadcast");
    printf("kind: %s\n", long_name.kind);
    return 0;
}

/* 3f: structs, which came before objects.
 *
 * A struct groups related variables into one type. It's what classes grew out of:
 * a class is roughly a struct + functions that operate on it.
 *
 * main() is written for you, but it won't compile until you write the pieces it uses.
 * Expected output:
 *     Student #1: grade=93.5 class=CS101
 *     Student #2: grade=78.0 class=CS101
 *     Student #3: grade=88.2 class=CYBER200
 *     Average: 86.57
 *     sizeof(struct Student) = 40
 *     Student #1: grade=100.0 class=CS101
 *
 *     gcc -Wall -std=c11 student.c -o student && ./student
 */
#include <stdio.h>
#include <string.h>

struct Student {
    int id;
    float grade;
    char class_name[32];
};

struct Student make_student(int id, float grade, const char *class_name) {
    struct Student s;
    s.id = id;
    s.grade = grade;
    snprintf(s.class_name, sizeof s.class_name, "%s", class_name);
    return s;
}

void print_student(const struct Student *s) {
    printf("Student #%d: grade=%.1f class=%s\n", s->id, s->grade, s->class_name);
}

float average_grade(const struct Student *students, int count) {
    if (count <= 0) return 0.0f;
    float total = 0.0f;
    for (int i = 0; i < count; i++) {
        total += students[i].grade;
    }
    return total / (float)count;
}

int main(void) {
    struct Student roster[3];
    roster[0] = make_student(1, 93.5f, "CS101");
    roster[1] = make_student(2, 78.0f, "CS101");
    roster[2] = make_student(3, 88.2f, "CYBER200");

    for (int i = 0; i < 3; i++) {
        print_student(&roster[i]);
    }
    printf("Average: %.2f\n", average_grade(roster, 3));
    printf("sizeof(struct Student) = %zu\n", sizeof(struct Student));

    struct Student *best = &roster[0];  /* a pointer to roster[0], not a copy */
    best->grade = 100.0f;               /* so this changes roster[0] itself */
    print_student(&roster[0]);
    return 0;
}

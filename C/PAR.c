#include <stdio.h>
#include <stdlib.h>

typedef struct node{
    int value;
    struct node *next;
} Node;

void add(Node *head, int value) {
    Node *p = (Node*)malloc(sizeof(Node));
    Node *q = head;
    p -> value = value;
    p -> next = NULL;
    while (q -> next) {
        q = q -> next;
    }
    q -> next = p;

}

int main() {
    Node *head = (Node*)malloc(sizeof(Node));
    head -> next = NULL;
    head -> value = 0;
    add(head, 123);
    add(head, 12);
    add(head, 23);

    return 0;
}
#include <stdio.h>

int main() {
    int n;

    // Input number of states
    printf("Enter number of parser states: ");
    scanf("%d", &n);

    int conflicts[n];

    // Input conflict count for each state
    for(int i = 0; i < n; i++) {
        printf("Enter conflict count for state %d: ", i + 1);
        scanf("%d", &conflicts[i]);
    }

    printf("\n===== Parser State Analysis =====\n");
    printf("State\tConflicts\tStatus\n");

    // Analyze and display results
    for(int i = 0; i < n; i++) {
        printf("%d\t%d\t\t", i + 1, conflicts[i]);

        if(conflicts[i] > 1) {
            printf("Conflict-Prone\n");
        } else {
            printf("Stable\n");
        }
    }

    return 0;
}
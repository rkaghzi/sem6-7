#include <iostream>
using namespace std;

// Maximum number of intervals (not used in this implementation but kept for reference)
const int MAX = 100;

// Structure to represent an interval with a start and end time
struct Interval {
    int start;
    int end;
};

// Function to sort intervals by their start time using a simple bubble sort
void sortIntervalsByStart(Interval arr[], int n) {
    for (int i = 0; i < n - 1; ++i) {
        for (int j = i + 1; j < n; ++j) {
            if (arr[i].start > arr[j].start) {
                // Swap intervals if they are out of order
                Interval temp = arr[i];
                arr[i] = arr[j];
                arr[j] = temp;
            }
        }
    }
}

// Function to check if two intervals overlap
bool doOverlap(Interval a, Interval b) {
    // Two intervals overlap if they are not completely disjoint
    return !(a.end < b.start || b.end < a.start);
}

// Function to find the minimum number of red intervals needed to cover all blue intervals
int minimumRedIntervalsToCoverBlue(Interval blue[], int nBlue, Interval red[], int nRed) {
    // Step 1: Sort the blue intervals by their start time
    sortIntervalsByStart(blue, nBlue);

    int redUsed = 0; // Counter for the number of red intervals used
    int i = 0;       // Pointer to iterate through blue intervals

    // Step 2: Iterate through all blue intervals
    while (i < nBlue) {
        Interval currentBlue = blue[i]; // Current blue interval to cover
        int bestIndex = -1;            // Index of the best red interval to use
        int maxEnd = -1;               // Maximum end time of overlapping red intervals

        // Step 3: Find the red interval that overlaps with the current blue interval
        // and extends the farthest
        for (int j = 0; j < nRed; ++j) {
            if (doOverlap(currentBlue, red[j])) {
                if (red[j].end > maxEnd) {
                    bestIndex = j;
                    maxEnd = red[j].end;
                }
            }
        }

        // If no red interval can cover the current blue interval, return -1
        if (bestIndex == -1) {
            return -1;
        }

        // Step 4: Use the selected red interval to cover as many blue intervals as possible
        redUsed++;
        int coverEnd = red[bestIndex].end;

        // Move the pointer to the next blue interval that is not covered
        while (i < nBlue && blue[i].start <= coverEnd) {
            i++;
        }
    }

    // Return the total number of red intervals used
    return redUsed;
}

// Main function to test the logic
int main() {
    // Define blue intervals (intervals to be covered)
    Interval blue[] = {{0, 2}, {5, 5}, {7, 10}, {11, 13}};
    int nBlue = 4; // Number of blue intervals

    // Define red intervals (intervals available for covering blue intervals)
    Interval red[] = {{0, 4}, {2, 5}, {4, 8}, {9, 10}, {9, 11}, {10, 12}, {11, 12}};
    int nRed = 7; // Number of red intervals

    // Calculate the minimum number of red intervals needed
    int result = minimumRedIntervalsToCoverBlue(blue, nBlue, red, nRed);

    // Output the result
    cout << "Minimum red intervals needed: " << result << endl;

    return 0;
}
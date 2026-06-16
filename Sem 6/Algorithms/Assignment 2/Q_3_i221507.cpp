#include <iostream>
#include <queue>
#include <functional> // For std::greater (min-heap comparator)
using namespace std;

// Part (a): Finding the top k highest-scoring gardens
class PakFlora {
public:
    // Function to find the top k highest-scoring gardens
    int* findTopKHighestGardens(pair<int, int> gardens[], int n, int k) {
        // Create a min-heap to maintain the top k gardens using a vector as the underlying container
        priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> minHeap;

        // Traverse through the list of gardens
        for (int i = 0; i < n; i++) {
            int score = gardens[i].first;
            int regNum = gardens[i].second;

            // If the heap has less than k elements, add the new garden
            if (minHeap.size() < k) {
                minHeap.push(gardens[i]);
            }
            // If the heap is full, only add the garden if its score is higher than the smallest score in the heap
            else if (score > minHeap.top().first) {
                minHeap.pop();
                minHeap.push(gardens[i]);
            }
        }

        // Create an array to store the registration numbers of the top k gardens
        int* topKGardens = new int[k];

        // Extract the top k gardens' registration numbers from the heap
        int idx = 0;
        while (!minHeap.empty()) {
            topKGardens[idx++] = minHeap.top().second;
            minHeap.pop();
        }

        // Return the list of registration numbers (order doesn't matter)
        return topKGardens;
    }
};

// Part (b): Extract gardens with scores exceeding a threshold x
class PakFloraMaxHeap {
public:
    // Function to extract all gardens with scores strictly greater than x
    int* extractGardensAboveThreshold(priority_queue<pair<int, int>>& maxHeap, int x, int& resultCount) {
        // Dynamically allocate memory for the result array (we don't know the size in advance)
        int* result = new int[100];  // Allocate a large enough array, dynamically resizing would be an improvement

        // Extract gardens from the max-heap while the root has a score greater than x
        resultCount = 0;
        while (!maxHeap.empty()) {
            int score = maxHeap.top().first;
            int regNum = maxHeap.top().second;

            // If the score exceeds the threshold, add the garden to the result
            if (score > x) {
                result[resultCount++] = regNum;
                maxHeap.pop();  // Remove the garden from the heap
            } else {
                break;  // As we are using a max-heap, all remaining gardens have a score <= x
            }
        }

        // Return the registration numbers of gardens with scores above the threshold
        return result;
    }
};

// Main function to demonstrate both parts of the problem
int main() {
    // Sample gardens with score and registration number (score, regNum)
    pair<int, int> gardens[] = {
        {90, 101}, {80, 102}, {70, 103}, {85, 104}, {95, 105},
        {92, 106}, {78, 107}, {88, 108}
    };
    int n = sizeof(gardens) / sizeof(gardens[0]); // Calculate the number of gardens

    // Number of top gardens to find (Part a)
    int k = 3;

    // Create an instance of PakFlora for Part (a)
    PakFlora pakFlora;
    int* topKGardens = pakFlora.findTopKHighestGardens(gardens, n, k);

    // Print the top k highest-scoring gardens
    cout << "Top " << k << " Highest-Scoring Gardens (Registration Numbers):\n";
    for (int i = 0; i < k; i++) {
        cout << topKGardens[i] << " ";
    }
    cout << "\n";

    // Sample gardens for Part (b) in a max-heap
    priority_queue<pair<int, int>> maxHeap;
    for (int i = 0; i < n; i++) {
        maxHeap.push(gardens[i]);
    }

    // Threshold score for Part (b)
    int x = 85;

    // Create an instance of PakFloraMaxHeap for Part (b)
    PakFloraMaxHeap pakFloraMaxHeap;
    int resultCount = 0;
    int* gardensAboveThreshold = pakFloraMaxHeap.extractGardensAboveThreshold(maxHeap, x, resultCount);

    // Print the registration numbers of gardens with scores above the threshold
    cout << "Gardens with scores greater than " << x << ":\n";
    for (int i = 0; i < resultCount; i++) {
        cout << gardensAboveThreshold[i] << " ";
    }
    cout << "\n";

    // Cleanup dynamically allocated memory
    delete[] topKGardens;
    delete[] gardensAboveThreshold;

    return 0;
}

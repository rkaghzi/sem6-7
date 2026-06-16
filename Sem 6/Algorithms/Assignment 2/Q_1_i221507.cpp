#include <iostream>
#include <vector>
#include <cmath>

using namespace std;

class DAryHeap {
private:
    vector<int> heap;
    int d;
    bool isMax;

    int parent(int i) { return (i - 1) / d; }
    int child(int i, int k) { return d * i + k; }

    void heapifyUp(int i) {
        while (i > 0) {
            int p = parent(i);
            if ((isMax && heap[i] > heap[p]) || (!isMax && heap[i] < heap[p])) {
                swap(heap[i], heap[p]);
                i = p;
            } else {
                break;
            }
        }
    }

    void heapifyDown(int i) {
        while (true) {
            int best = i;
            for (int k = 1; k <= d; ++k) {
                int c = child(i, k);
                if (c < heap.size() && ((isMax && heap[c] > heap[best]) || (!isMax && heap[c] < heap[best]))) {
                    best = c;
                }
            }
            if (best == i) break;
            swap(heap[i], heap[best]);
            i = best;
        }
    }

public:
    DAryHeap(int d, bool isMax) : d(d), isMax(isMax) {}

    void insert(int val) {
        heap.push_back(val);
        heapifyUp(heap.size() - 1);
    }

    void extract() {
        if (heap.empty()) {
            cout << "Heap is empty!" << endl;
            return;
        }
        cout << "Extracted: " << heap[0] << endl;
        heap[0] = heap.back();
        heap.pop_back();
        heapifyDown(0);
    }

    void printHeap() {
        int level = 0, count = 1;
        for (int i = 0; i < heap.size(); ++i) {
            cout << heap[i] << " ";
            if (i + 1 == count) {
                cout << endl;
                level++;
                count += pow(d, level);
            }
        }
        cout << endl;
    }
};

int main() {
    int d;
    string heapType;
    
    // Read heap type from console
    cout << "Enter d and heap type (min/max): ";
    cin >> d >> heapType;
    bool isMax = (heapType == "max");

    DAryHeap heap(d, isMax);

    string command;
    while (true) {
        cout << "Enter operation (ins/extract/print/exit): ";
        cin >> command;
        
        if (command == "ins") {
            int num;
            cout << "Enter numbers to insert (end with -1): ";
            while (cin >> num && num != -1) {
                heap.insert(num);
            }
        } 
        else if (command == "extract") {
            heap.extract();
        } 
        else if (command == "print") {
            cout << "Heap Structure:\n";
            heap.printHeap();
        } 
        else if (command == "exit") {
            break;
        } 
        else {
            cout << "Invalid command!" << endl;
        }
    }

    return 0;
}

#include <iostream>
using namespace std;

// Merge two sorted subarrays and count inversions
long long merge(int arr[], int temp[], int left, int mid, int right) {
    int i = left;
    int j = mid + 1;
    int k = left;
    long long invCount = 0;

    while (i <= mid && j <= right) {
        if (arr[i] <= arr[j]) {
            temp[k++] = arr[i++];
        } else {
            temp[k++] = arr[j++];
            invCount += (mid - i + 1);
        }
    }

    while (i <= mid) {
        temp[k++] = arr[i++];
    }

    while (j <= right) {
        temp[k++] = arr[j++];
    }

    for (int i = left; i <= right; i++) {
        arr[i] = temp[i];
    }

    return invCount;
}

long long mergeAndCount(int arr[], int temp[], int left, int right) {
    if (left >= right) return 0;

    int mid = left + (right - left) / 2;
    long long invCount = 0;

    invCount += mergeAndCount(arr, temp, left, mid);
    invCount += mergeAndCount(arr, temp, mid + 1, right);
    invCount += merge(arr, temp, left, mid, right);

    return invCount;
}

long long countInversions(int arr[], int n) {
    int* temp = new int[n];
    long long invCount = mergeAndCount(arr, temp, 0, n - 1);
    delete[] temp;
    return invCount;
}

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);

    int t;
    cin >> t;

    while (t--) {
        int n;
        cin >> n;
        int* scores = new int[n];

        for (int i = 0; i < n; i++) {
            cin >> scores[i];
        }

        cout << countInversions(scores, n) << '\n';
        delete[] scores;
    }

    return 0;
}

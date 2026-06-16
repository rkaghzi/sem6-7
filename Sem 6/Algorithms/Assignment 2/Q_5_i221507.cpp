#include <iostream>
using namespace std;

const int MAXN = 1'000'005;
int repairTimes[MAXN];

// Function to check if it's possible to assign phones to k shops with max time 'maxTime'
bool canDistributePhones(int repairTimes[], int n, int k, long long maxTime) {
    int shopCount = 1;
    long long currentTime = 0;

    for (int i = 0; i < n; i++) {
        if ((long long)repairTimes[i] > maxTime) return false; // cannot assign this phone

        if (currentTime + repairTimes[i] <= maxTime) {
            currentTime += repairTimes[i];
        } else {
            shopCount++;
            currentTime = repairTimes[i];
            if (shopCount > k) return false;
        }
    }

    return true;
}

long long findMinRepairTime(int n, int k, int repairTimes[]) {
    long long left = 0, right = 0;

    for (int i = 0; i < n; i++) {
        if (repairTimes[i] > left) {
            left = repairTimes[i];
        }
        right += repairTimes[i];
    }

    long long result = right;

    while (left <= right) {
        long long mid = left + (right - left) / 2;
        if (canDistributePhones(repairTimes, n, k, mid)) {
            result = mid;
            right = mid - 1;
        } else {
            left = mid + 1;
        }
    }

    return result;
}

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);

    int t;
    cin >> t;

    while (t--) {
        int n, k;
        cin >> n >> k;
        for (int i = 0; i < n; i++) {
            cin >> repairTimes[i];
        }
        cout << findMinRepairTime(n, k, repairTimes) << '\n';
    }

    return 0;
}

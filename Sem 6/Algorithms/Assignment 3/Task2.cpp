#include <iostream>
#include <vector>
#include <algorithm>

using namespace std;

enum class Direction { DOWN, RIGHT };

vector<Direction> findMinimumCostPath(vector<vector<int>> grid) {
    int m = grid.size();
    int n = grid[0].size();

    // Create a DP table to store the minimum cost to reach each cell
    vector<vector<int>> dp(m, vector<int>(n, 0));
    // Create a table to store the direction taken to reach each cell
    vector<vector<Direction>> path(m, vector<Direction>(n));

    // Initialize the DP table
    dp[0][0] = grid[0][0];

    // Fill the first row (can only come from the left)
    for (int j = 1; j < n; ++j) {
        dp[0][j] = dp[0][j - 1] + grid[0][j];
        path[0][j] = Direction::RIGHT;
    }

    // Fill the first column (can only come from above)
    for (int i = 1; i < m; ++i) {
        dp[i][0] = dp[i - 1][0] + grid[i][0];
        path[i][0] = Direction::DOWN;
    }

    // Fill the rest of the DP table
    for (int i = 1; i < m; ++i) {
        for (int j = 1; j < n; ++j) {
            if (dp[i - 1][j] < dp[i][j - 1]) {
                dp[i][j] = dp[i - 1][j] + grid[i][j];
                path[i][j] = Direction::DOWN;
            } else {
                dp[i][j] = dp[i][j - 1] + grid[i][j];
                path[i][j] = Direction::RIGHT;
            }
        }
    }

    // Backtrack to find the path
    vector<Direction> result;
    int i = m - 1, j = n - 1;
    while (i > 0 || j > 0) {
        if (path[i][j] == Direction::DOWN) {
            result.push_back(Direction::DOWN);
            --i;
        } else {
            result.push_back(Direction::RIGHT);
            --j;
        }
    }

    // Reverse the path to get the correct order
    reverse(result.begin(), result.end());
    return result;
}

// Helper function to print the path
void printPath(const vector<Direction>& path) {
    for (const auto& dir : path) {
        if (dir == Direction::DOWN) {
            cout << "DOWN ";
        } else {
            cout << "RIGHT ";
        }
    }
    cout << endl;
}

int main() {
    vector<vector<int>> grid = {
        {5, 1, 1},
        {2, 4, 7},
        {2, 4, 5},
        {5, 6, 3}
    };

    vector<Direction> path = findMinimumCostPath(grid);
    cout << "Minimum cost path: ";
    printPath(path);

    return 0;
}
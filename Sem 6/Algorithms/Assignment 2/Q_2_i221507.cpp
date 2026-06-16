#include <iostream>
#include <string.h>
#include <string>

using namespace std;

class FiniteAutomataMatcher {
public:
    FiniteAutomataMatcher(int p, string patterns[]) {
        this->p = p;
        this->patterns = patterns;
        buildTransitionTables();
    }

    void buildTransitionTables() {
        for (int i = 0; i < p; ++i) {
            buildTransitionTable(patterns[i], i);
        }
    }

    void buildTransitionTable(const string& pattern, int patternIndex) {
        int m = pattern.length();
        int states = m + 1; // States are from 0 to m
        for (int state = 0; state < states; ++state) {
            for (int ch = 0; ch < 256; ++ch) {
                transitionTables[patternIndex][state][ch] = getNextState(pattern, state, (char)ch);
            }
        }
    }

    int getNextState(const string& pattern, int state, char ch) {
        if (state < pattern.length() && (pattern[state] == '?' || pattern[state] == ch)) {
            return state + 1;
        }
        return 0; // Fallback to the initial state
    }

    void search(int m, string textLines[]) {
        for (int lineIndex = 0; lineIndex < m; ++lineIndex) {
            string line = textLines[lineIndex];
            bool foundMatch = false;
            cout << "Matches in Line " << lineIndex + 1 << ":" << endl;

            for (int i = 0; i < p; ++i) {
                string pattern = patterns[i];
                int state = 0;

                for (int j = 0; j < line.length(); ++j) {
                    state = transitionTables[i][state][line[j]];

                    if (state == pattern.length()) {
                        foundMatch = true;
                        cout << pattern << ": " << line.substr(j - pattern.length() + 1, pattern.length()) 
                             << " at index " << j - pattern.length() + 1 << endl;
                        break;
                    }
                }
            }

            if (!foundMatch) {
                cout << "No match found" << endl;
            }
        }
    }

private:
    int p; // Number of patterns
    string* patterns; // Array of patterns
    int transitionTables[10][20][256]; // Transition table for up to 10 patterns and max 20 characters per pattern (limit sizes to avoid dynamic allocation)
};

int main() {
    int p;  // Number of patterns
    cin >> p;
    cin.ignore();  // To ignore the newline after the integer input

    string patterns[10];  // Limit to 10 patterns for simplicity
    for (int i = 0; i < p; ++i) {
        getline(cin, patterns[i]);
    }

    int m;  // Number of text lines
    cin >> m;
    cin.ignore();  // To ignore the newline after the integer input

    string textLines[10];  // Limit to 10 lines for simplicity
    for (int i = 0; i < m; ++i) {
        getline(cin, textLines[i]);
    }

    FiniteAutomataMatcher matcher(p, patterns);
    matcher.search(m, textLines);

    return 0;
}

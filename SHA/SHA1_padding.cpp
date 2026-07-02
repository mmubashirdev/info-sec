#include <iostream>
using namespace std;

int main() {
    string input;
    cout << "Enter message: ";
    getline(cin, input);

    string binary = "";

    // Step 1: Convert to binary (8 bits per character)
    for (char c : input) {
        for (int i = 7; i >= 0; i--) {
            if (c & (1 << i))
                binary += "1";
            else
                binary += "0";
        }
    }

    long originalLength = binary.length();

    // Step 2: Add '1' bit
    binary += "1";

    // Step 3: Add 0s until length ≡ 448 (mod 512)
    while (binary.length() % 512 != 448) {
        binary += "0";
    }

    // Step 4: Append original length (64-bit binary)
    string lenBits = "";
    for (int i = 63; i >= 0; i--) {
        if (originalLength & (1LL << i))
            lenBits += "1";
        else
            lenBits += "0";
    }

    binary += lenBits;

    // Output
    cout << "\nPadded Binary Message:\n";
    cout << binary << endl;

    return 0;
}
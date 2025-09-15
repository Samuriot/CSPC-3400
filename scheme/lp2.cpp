#include <iostream>
using namespace std;

int main() {
    long int prev = 1;
    long int curr = 2;
    long int sum = 0;
    while(curr <= 1000000000) {
        if(curr % 2 == 0) sum += curr;
        int temp = prev;
        prev = curr;
        curr = curr + temp;
    }

    cout << sum << endl;
    return 0;
}
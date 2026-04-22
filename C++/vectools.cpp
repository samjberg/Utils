
#include <iostream>
#include <vector>
#include <string>
#include <algorithm>
#include "vectools.h"

using namespace std;

int main(int argc, char** argv) {
    vector<int> lst = {5, 7, 2, 18, 4, 32, 9, 15, 6};



    for (int i=0; i<20; ++i) {
        if (contains(lst, i)) {
            cout << "lst contains " << i << endl;
        }

    }


    cout << "32 appears at index" << index(lst, 32) << endl;


    return 0;
}



#include <iostream>
#include <string>
#include <vector>
#include <sstream>


std::vector<std::string> segmentstr(std::string str, size_t num_segments) {
    size_t len = str.size();
    size_t stride = len / num_segments;
    std::vector<std::string> segmented_str;
    for (int i=0; i<len; i+=stride) {
        int rem_len = len - i;
        if (rem_len < stride) {
            if ((static_cast<float>(stride-rem_len)) < (static_cast<float>(stride)/2.0)) {
                segmented_str.emplace_back(str.substr(i, rem_len));
            }
            else{
                segmented_str.back() += str.substr(i, rem_len);
            }
            break;
        }
        size_t substr_len = std::min<size_t>(stride, rem_len);
        segmented_str.emplace_back(str.substr(i, substr_len));
    }
    return segmented_str;
}

int main(int argc, char** argv) {

    std::string s = argv[1];
    size_t num_segments = 3;
    
    std::stringstream ss;
    if (argc > 2) {
        ss << argv[2];
        ss >> num_segments;
    }

    std::vector<std::string> lst = segmentstr(s, num_segments);

    std::cout << s << std::endl;
    for (std::string str : lst) {
        std::cout << str << std::endl;
    }

    std::cout << lst.size() << std::endl;


    return 0;
}

#ifndef STRINGTOOLS_H
#define STRINGTOOLS_H

#include <iostream>
#include <string>
#include <vector>
#include <unordered_map>
#include <algorithm>
#include <cmath>
#include <complex>


inline std::vector<std::string> splitstr(std::string str, char delim='\n') {
    int i = 0;
    int prev_i = 0;
    int l = str.size();
    std::vector<std::string> results;
    while (i < l) {
        i = str.find(delim, prev_i);
        if (i == std::string::npos || i <= prev_i) {
          break;
        }

        results.emplace_back(str.substr(prev_i, i - prev_i + 1));
        prev_i = i + 1;
    }
    return results;
}

inline std::vector<std::string> splitstr(std::string str, std::string delim) {
    int i = 0;
    int prev_i = 0;
    int l = str.size();
    std::vector<std::string> results;
    while (i < l) {
        i = str.find(delim, prev_i);
        if (i == std::string::npos || i <= prev_i) {
          break;
        }
        results.emplace_back(str.substr(prev_i, i - prev_i + 1));
        prev_i = i + 1;
    }
    return results;
}

inline std::string joinstr(std::vector<std::string> lst, std::string delim="\n") {
    std::string str = lst.size() > 0 ? lst[0] : "";
    for (int i=1; i<lst.size(); ++i) {
        str += delim + lst[i];
    }
    return str;
}

inline std::string joinstr(std::vector<std::string> lst, char delim='\n') {
    std::string str = lst.size() > 0 ? lst[0] : "";
    for (int i=1; i<lst.size(); ++i) {
        str += delim + lst[i];
    }
    return str;
}


inline std::vector<std::string> segmentstr(std::string str, size_t num_segments) {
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

template <typename _numT>
std::string bitstr(_numT num, size_t bits=0) {
    if (bits == 0) {
        bits = static_cast<size_t>(std::log2(num)) + 1;
        std::cout << "bits: " << bits  << std::endl;
    }
    std::vector<char> stk;
    while (num > 0) {
        div_t divres = div(num, 2);
        num = divres.quot;
        stk.emplace_back(std::to_string(divres.rem)[0]);

    }
    std::string s;
    size_t len = stk.size();
    for (int i=0; i<len; ++i) {
        s += stk.back();
        stk.pop_back();
    }
    size_t bits_remaining = bits - s.size();
    std::string prefix(bits - s.size(), '0');
    return prefix + s;
}

template <typename _numT>
_numT bitrev(_numT num, size_t bits=0) {
    if (bits == 0) {
        bits = static_cast<size_t>(std::log2(num)) + 1;
    }
    _numT rev = 0;
    for (int i=0; i<bits; ++i) {
        rev = (rev << 1) | (num & 1);
        num >>= 1;
    }
    return rev;
}

template <typename _numT>
std::complex<_numT> bitrev(std::complex<_numT> num, std::complex<_numT> bits=std::complex(0, 0)) {
    if (bits.real() == 0 && bits.complex == 0) {
        bits.real() = static_cast<_numT>(std::log2(num.real())) + 1;
        bits.complex() = static_cast<_numT>(std::log2(num.complex())) + 1;
    }
    std::complex<_numT> rev = 0;
    for (int i=0; i<bits.real(); ++i) {
        rev = (rev << 1) | (num & 1);
        num >>= 1;
    }
    for (int i=0; i<bits.imag(); ++i) {
        rev = (rev << 1) | (num & 1);
        num >>= 1;
    }
    return rev;
}


inline std::vector<std::string> parseargs(int argc, char** argv) {


}




#endif

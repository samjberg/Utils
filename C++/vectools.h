#ifndef VECTOOLS_H
#define VECTOOLS_H

#include <iostream>
#include <vector>
#include <string>
#include <algorithm>

const size_t npos = std::string::npos;

template <typename T>
inline bool contains(std::vector<T> vec, T val) {
    return std::find(vec.begin(), vec.end(), val) != vec.end();
}

template <typename T>
inline size_t index(std::vector<T> vec, T val) {
    size_t idx = std::find(vec.begin(), vec.end(), val) - vec.begin();
    return idx != vec.size() ? idx : npos;
}

#endif

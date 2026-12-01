#include <algorithm>
#include <fstream>
#include <iostream>
#include <unordered_map>
#include <utility>
#include <vector>

int main() {
    std::ifstream file("day1new.txt");
    if (!file.is_open()) {
        std::cout << "File not Found\n";
        return 1;
    }

    int num;
    std::vector<int> nums;
    while (file >> num) {
        nums.push_back(num);
    }
    file.close();

    std::unordered_map<int, int> freq;
    for (int i = 0; i < nums.size(); i++) {
        freq[nums[i]] += 1;
    }

    std::vector<std::pair<int, int>> items;
    for (const auto& [number, count] : freq) {
        items.push_back({count, number});
    }

    std::sort(items.begin(), items.end());

    int n = items.size();
    int limit = std::min(3, n);

    std::cout << "Top 3 Least Frequent:\n";
    for (int i = 0; i < limit; i++) {
        std::cout << "Number: " << items[i].second << " | Count: " << items[i].first << "\n";
    }

    std::cout << "\nTop 3 Most Frequent:\n";
    for (int i = 0; i < limit; i++) {
        int idx = n - 1 - i;
        std::cout << "Number: " << items[idx].second << " | Count: " << items[idx].first << "\n";
    }

    return 0;
}

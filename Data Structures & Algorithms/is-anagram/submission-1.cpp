class Solution {
public:
    bool isAnagram(string s, string t) {
        if (s.length() != t.length()) return false;
        std::unordered_map<char, int> letters;
        for (int i = 0; i < s.length(); i++) {
            letters[s[i]] += 1;
            letters[t[i]] -= 1;
        }

        for (const auto& [key, value] : letters) {
            if (value != 0) return false;
        } 
        return true;
    }
};

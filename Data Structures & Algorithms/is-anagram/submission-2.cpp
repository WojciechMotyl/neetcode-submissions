class Solution {
public:
    bool isAnagram(string s, string t) {
        if (s.length() != t.length()) return false;
        std::array<int,26> letters{};
        for (int i = 0; i < s.length(); i++) {
            letters[s[i] - 'a'] += 1;
            letters[t[i] - 'a'] -= 1;
        }

        for (const auto& value : letters) {
            if (value != 0) return false;
        } 
        return true;
    }
};

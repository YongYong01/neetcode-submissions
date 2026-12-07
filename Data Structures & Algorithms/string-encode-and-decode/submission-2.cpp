class Solution {
public:

    string encode(vector<string>& strs) {
        string e_string = "";
        for(auto word : strs){
            e_string += to_string(word.length()) + "#" + word;
        }
        return e_string;
    }

    vector<string> decode(string s) {
        int i = 0;
        std::vector<string> result;
        while(i < s.length()){
            int j = i;
            string length = "";
            while(s[j] != '#'){
                length += s[j];
                j++;
            }
            string d_string = "";
            for(int w = j + 1;w < j + 1 + stoi(length); w++){
                d_string += s[w];
            }
            i = j + 1 + stoi(length);
            result.push_back(d_string);
        }
        return result;

    }
};

#include <iostream>
#include <map>
#include <string>
using namespace std;

class Solution {
public:
    bool isAnagram(string s, string t) {
        map <char, int> record;
        for (char a : s){
            if (record[a]){
                record[a] +=1;
            }else{
                record[a] = 1;
            }
        }
        for (char x : t){
            if (record[x]){
                record[x] -= 1;
            }
            else{
                return false;
            }
        }
        for (auto& [k,v] : record){
            if (v != 0){
                return false;
            }
        }
        return true;
    }
};

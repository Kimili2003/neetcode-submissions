#include <set>
using namespace std;

class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        set<int> hasDup = {};
        for (int x : nums){
            if (hasDup.contains(x)){
                return true;
            }
            else{
                hasDup.insert(x);
            }
        }
        return false;
    }
};
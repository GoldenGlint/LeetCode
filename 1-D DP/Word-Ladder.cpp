#include <iostream>
#include <vector>
#include <unordered_map>
#include <unordered_set>
#include <algorithm>

using namespace std;

bool compareWord(string &a, string &b){
    if(a.length()!=b.length()){
        return false;
    }
    int diff=0;
    for(int i=0; i<a.length(); i++){
        if(a[i]!=b[i]){
            diff++;
        }
    }
    if(diff>1){
        return false;
    }
    return diff==1;
}
class Solution {
public:
    
    int ladderLength(string beginWord, string endWord, vector<string>& wordList) {
       

        unordered_set<string> wordSet(wordList.begin(), wordList.end());

        if(!wordSet.count(endWord)){
            return 0;
        }

        vector<string> words = wordList;
        words.push_back(beginWord);
        

        int n=wordList.size();

        vector<int> dp(wordList.size()+1, INT_MAX);
        dp[n]=1;

        for(int k=0; k<n; k++){
            bool changed=false;
            for(int i=0; i<=n; i++){
                if(dp[i]==INT_MAX){
                    continue;
                }
                for(int j=0; j<n; j++){
                    if(compareWord(words[i], words[j])){
                        if(dp[i]+1 < dp[j]){
                            dp[j]=dp[i]+1;
                            changed=true;
                        }
                    }
                }
                
            }
            if(!changed){
                break;
            }

        }

        for(int i=0; i<n; i++){
            if(words[i]==endWord){
                if(dp[i]==INT_MAX){
                    return 0;
                }
                return dp[i];
            }
        }

        return 0;
    }
};


int main()
{

    Solution sol;

    // Example 1
    string beginWord1 = "hit";
    string endWord1 = "cog";
    vector<string> wordList1 = {
        "hot", "dot", "dog", "lot", "log", "cog"
    };

    cout << "Test 1: "
         << sol.ladderLength(beginWord1, endWord1, wordList1)
         << endl;

    // Expected: 5


    // Example 2
    string beginWord2 = "hit";
    string endWord2 = "cog";
    vector<string> wordList2 = {
        "hot", "dot", "dog", "lot", "log"
    };

    cout << "Test 2: "
         << sol.ladderLength(beginWord2, endWord2, wordList2)
         << endl;

    // Expected: 0

    return 0;

    
}
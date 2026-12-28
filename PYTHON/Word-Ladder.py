from collections import deque

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        words=set(wordList)
        if not endWord in words:
            return 0
        q=deque([(beginWord, 1)])
        while q:
            alpha="abcdefghijklmnopqrstuvwxyz"
            word, distance=q.popleft()
            if word==endWord:
                return distance
            for i in range(len(word)):
                for l in range(26):
                    newWord=word[:i]+alpha[l]+word[i+1:]
                    if newWord in words:
                        words.remove(newWord)
                        q.append([newWord, distance+1])
        return 0

solution=Solution()
print(solution.ladderLength( "hit", "cog", ["hot","dot","dog","lot","log","cog"]))
print(solution.ladderLength( "hit", "cog", ["hot","dot","dog","lot","log"]))
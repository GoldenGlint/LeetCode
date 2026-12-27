import math
import heapq
class Solution:
    def reorganizeString(self, s: str) -> str:
        freq=dict()
        for char in s:
            if char in freq:
                freq[char]+=1
            else:
                freq[char]=1
        if(max(freq.values())>math.ceil(len(s)/2)):
            return ""
        
        heap = []
        for char, count in freq.items():
            heap.append((-count, char))
        heapq.heapify(heap)

        prevCount=0
        prevChar=""
        ans=[]

        while heap:
            count, char = heapq.heappop(heap)
            ans.append(char)
            count+=1
            if prevCount<0:
                heapq.heappush(heap, (prevCount, prevChar))
            prevCount=count
            prevChar=char
        return "".join(ans)

solution=Solution()
print(solution.reorganizeString("aab"))
print(solution.reorganizeString("aaab"))
class node:
    def __init__(self, key, val):
        self.key=key
        self.val=val
        self.next=None
        self.prev=None

class LRUCache:

    def __init__(self, capacity: int):
        self.hashmap={}
        self.capacity=capacity

        self.first=node(0, 0)
        self.last=node(0, 0)

        self.first.next=self.last
        self.last.prev=self.first
        
    def remove(self, n):
        n.prev.next=n.next
        n.next.prev=n.prev

    def insert(self, n):
        prev=self.last.prev
        prev.next=n
        n.prev=prev
        n.next=self.last
        self.last.prev=n


    # 1 2 3
    def get(self, key: int) -> int:
        if key not in self.hashmap:
            return -1
        
        n=self.hashmap[key]
        self.remove(n)
        self.insert(n)
        
        return n.val

    def put(self, key: int, value: int) -> None:
        if key in self.hashmap:
            self.remove(self.hashmap[key])

        n=node(key, value)
        self.insert(n)
        self.hashmap[key]=n

        if len(self.hashmap)>self.capacity:
            lru=self.first.next
            self.remove(lru)
            del self.hashmap[lru.key]
        

        


lRUCache = LRUCache(2)

lRUCache.put(1, 1)
lRUCache.put(2, 2)
print(lRUCache.get(1))  # 1

lRUCache.put(3, 3)
print(lRUCache.get(2))  # -1

lRUCache.put(4, 4)
print(lRUCache.get(1))  # -1
print(lRUCache.get(3))  # 3
print(lRUCache.get(4))  # 4
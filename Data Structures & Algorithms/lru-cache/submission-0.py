class Node:
    def __init__(self, key=0, prev=None, next=None):
        self.key = key
        self.prev = prev
        self.next = next

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head

    def remove(self, key):
        curr = self.head.next
        while curr.next:
            if curr.key == key:
                curr.prev.next = curr.next
                curr.next.prev = curr.prev
                break
            curr = curr.next
        
    def addEnd(self, key):
        newNode = Node(key)
        newNode.next = self.tail
        newNode.prev = self.tail.prev
        newNode.prev.next = newNode
        newNode.next.prev = newNode

    def updateAccess(self, key):
        self.remove(key)
        self.addEnd(key)
        

    def get(self, key: int) -> int:
        val = self.cache.get(key, None)
        if not val:
            return -1 
        else:
            self.updateAccess(key)
            return val

    def put(self, key: int, value: int) -> None:
        exists = self.cache.get(key, False)
        self.cache[key] = value
        if exists:
            self.updateAccess(key)
        else:
            self.addEnd(key)
            if len(self.cache) > self.capacity:
                del self.cache[self.head.next.key]
                self.remove(self.head.next.key)

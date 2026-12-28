class Node:
    def __init__(self, key=0, value=0, prev=None, next=None):
        self.key = key
        self.value = value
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

    def remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev
        
    def addEnd(self, newNode):
        newNode.next = self.tail
        newNode.prev = self.tail.prev
        newNode.prev.next = newNode
        newNode.next.prev = newNode

    def updateAccess(self, node):
        self.remove(node)
        self.addEnd(node)
        

    def get(self, key: int) -> int:
        node = self.cache.get(key, -1)
        if node == -1:
            return -1 
        else:
            self.updateAccess(node)
            return node.value

    def put(self, key: int, value: int) -> None:
        node = self.cache.get(key, -1)
        if node != -1:
            node.value = value
            self.updateAccess(node)
        else:
            newNode = Node(key, value)
            self.cache[key] = newNode
            self.addEnd(newNode)
            if len(self.cache) > self.capacity:
                del self.cache[self.head.next.key]
                self.remove(self.head.next)

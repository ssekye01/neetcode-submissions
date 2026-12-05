class Node:
        def __init__(self, key = 0, val = 0, nxt = None, prev = None):
            self.val = val
            self.key = key
            self.nxt, self.prev = nxt, prev 
class LRUCache:
    def __init__(self, capacity: int):
        self.cache = {} 
        self.capacity = capacity
        self.left, self.right = Node(-1, 0), Node(-1, 0, None)
        self.left.nxt = self.right 
        self.right.prev = self.left

    def insert(self, node):
            nxt, prev = self.right, self.right.prev 
            node.nxt, node.prev = nxt, prev 
            nxt.prev, prev.nxt = node, node 
        
    def remove(self, node):
            nxt, prev = node.nxt, node.prev
            prev.nxt, nxt.prev = nxt, prev
            node.nxt, node.prev = None, None


    def get(self, key: int) -> int:
        value = -1
        if key in self.cache:
            value = self.cache[key][1]
            node = self.cache[key][0]
            self.remove(node)
            self.insert(node)
        return value

            
    def put(self, key: int, value: int) -> None:
        node = None
        if key in self.cache:
            node = self.cache[key][0]
            self.cache[key][1] = value
            node.val = value
            self.remove(node)
        else:
            if len(self.cache) + 1 > self.capacity:
                remove = self.left.nxt
                self.remove(remove)
                del self.cache[remove.key]
            node = Node(key, value)
            self.cache[key] = [node, value]
        self.insert(node)
        
        

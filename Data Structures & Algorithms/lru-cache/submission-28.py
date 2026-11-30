class Node:
    def __init__(self, key=0, val=0, next=None, prev=None):
        self.key, self.val = key, val
        self.next = next 
        self.prev = prev 

class LRUCache:
    def print_list(self):
        c = self.lru.next
        output = []
        while c != self.mru:
            output.append(c.val)
            c = c.next
        return output

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache_dict = dict()
        
        self.lru = Node(-1, -1)
        self.mru = Node(-1, -1)
        self.lru.next = self.mru
        self.mru.prev = self.lru

        self.current_length = 0

    def insert_node(self, node):
        last = self.mru.prev
        last.next = node
        node.next = self.mru
        node.prev = last
        self.mru.prev = node

    def remove_node(self, node):
        prv, nxt = node.prev, node.next
        
        prv.next = nxt
        nxt.prev = prv


    def get(self, key: int) -> int:

        if key in self.cache_dict:
            # remove the node
            # insert it
            self.remove_node(self.cache_dict[key])
            self.insert_node(self.cache_dict[key])
            return self.cache_dict[key].val
        else:
            return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache_dict:
            self.cache_dict[key].val = value
            # remove the node
            # insert it
            self.remove_node(self.cache_dict[key])
            self.insert_node(self.cache_dict[key])
        else:
            self.cache_dict[key] = Node(key, value)
            # insert node
            self.insert_node(self.cache_dict[key])
            self.current_length += 1
            if self.current_length > self.capacity:
                # remove it from the linked list, and remove it also from the dict
                del self.cache_dict[self.lru.next.key]
                self.remove_node(self.lru.next)
                self.current_length -= 1
                


# the linked list will link each key to its node
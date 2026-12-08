class DoublyNode:
    def __init__(self, val = -1, next = None, prev = None, key=-1):
        self.val = val
        self.next = next
        self.prev = prev
        self.key = key

class LRUCache:

    def __init__(self, capacity: int):
        # Initialize the dummy head and tail
        self.dummy_head = DoublyNode()
        self.dummy_tail = DoublyNode()

        # connect them
        self.dummy_head.next = self.dummy_tail
        self.dummy_tail.prev = self.dummy_head

        # Hasmap : To store key and reference(value)
        self.Hashmap = {}
        self.capacity = capacity
    
    def make_front(self, node):
        if self.dummy_head.next is node: return

        # detach node
        node.prev.next = node.next
        node.next.prev = node.prev

        # Insert after dummy_head
        old_front = self.dummy_head.next
        self.dummy_head.next = node
        
        node.prev = self.dummy_head
        node.next = old_front
        old_front.prev = node



    def get(self, key: int) -> int:
        if key not in self.Hashmap: return -1 # No value found 
        else: 
            node = self.Hashmap[key]

            if self.dummy_head.next is not node :
                self.make_front(node)
            
            return node.val

    def put(self, key: int, value: int) -> None:
        # If the key is not present 
        if key not in self.Hashmap:
            # create a new node and place after dummy_head
            new_node = DoublyNode(value, key=key)
            prev_front = self.dummy_head.next

            # Place new node after dummy_head
            self.dummy_head.next = new_node
            new_node.prev = self.dummy_head

            # connect the new_node with prev node
            new_node.next = prev_front
            prev_front.prev = new_node

            # Add key and val refrence to Hashmap
            self.Hashmap[key] = new_node

            # If Key-value exceed the capacity
            if len(self.Hashmap) > self.capacity:
                # Remove the value LRU i.e from tail
                old_tail = self.dummy_tail.prev
                self.dummy_tail.prev = old_tail.prev
                old_tail.prev.next = self.dummy_tail

                # Delete the key-refernce 
                del self.Hashmap[old_tail.key]
        else:
            # If key is present in Hashmap
            node = self.Hashmap[key]
            node.val = value

            if self.dummy_head is node: return # If its already a head
            else:
                # Make it front:
                self.make_front(node)




        


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)
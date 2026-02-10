class Linked_List:
    class __Node:  
        def __init__(self, element, prev_node, next_node):
            self.element = element
            self.prev = prev_node
            self.next = next_node

    #Performance: O(1)
    #Why: The method performs a fixed number of operations (creating and linking header and trailer and initializes the size counter to 0) that work regardless of the list size.
    def __init__(self):
        self.header = self.__Node(None, None, None)
        self.trailer = self.__Node(None, None, None)

        self.header.next = self.trailer
        self.trailer.prev = self.header

        self.size = 0

    #Performance: O(1)
    #Why: The list maintains the total count in self.size so the length is able to returned immediately in constant time.
    def __len__(self):
        return self.size
    
    #--------------Helper methods start--------------

    #Performance: O(1)
    #Why: Involves a fixed number of pointer reassignments (six: two for the new node, two for predecessor, two for successor) and a single size increment, independent of list size.
    def _insert_node_before(self, val, successor_node):
        """Internal utility to insert a new node with 'val' before 'successor_node' (O(1))."""
        predecessor_node = successor_node.prev
        new_node = self.__Node(val, predecessor_node, successor_node)
        predecessor_node.next = new_node
        successor_node.prev = new_node
        self.size += 1
        return new_node

    #Performance: O(1)
    #Why: Involves a fixed number of pointer reassignments (two) to bypass the deleted node, and a single size decrement, independent of list size.
    def _delete_node(self, node):
        """Internal utility to delete and unlink a given node (O(1))."""
        predecessor_node = node.prev
        successor_node = node.next
        predecessor_node.next = successor_node
        successor_node.prev = predecessor_node
        self.size -= 1
        return node.element

    #Performance: O(n) worst-case.
    #Why: The method uses traversal optimization, starting from the closest sentinel. In the worst-case (searching near the middle), it must traverse half of the 'n' elements, making it linearly dependent on the list size.
    def _get_node_at(self, index):
        """Internal utility to get the node at a valid index with traversal optimization (O(n))."""
        if index < self.size/2:
            current = self.header.next
            for _ in range(index):
                current = current.next
        else:
            current = self.trailer.prev
            for _ in range(self.size - 1 - index):
                current = current.prev
        return current

    #--------------Helper methods end--------------


    #Performance: O(1)
    #Why: Adding an element to the tail of the list involves updating a fixed number of pointers around trailer, handled by the O(1) helper method.
    def append_element(self, val):
        self._insert_node_before(val, self.trailer) 

    #Performance: O(1)
    #Why: Rotation is done by reassigning only six pointers to move the head to the tail, which works without considering list size.
    def rotate_left(self):
        if self.size <= 1:
            return
        
        original_head = self.header.next
        new_head = original_head.next
        original_tail = self.trailer.prev

        self.header.next = new_head
        new_head.prev = self.header

        original_head.prev = original_tail
        original_head.next = self.trailer
        original_tail.next = original_head
        self.trailer.prev = original_head

    #Performance: O(n)
    #Why: Insertion requires finding the location using the O(n) traversal helper, dominating the O(1) insertion step.
    def insert_element_at(self, val, index):
        if not (0 <= index < self.size):
            raise IndexError("Invalid Index: Must be 0 <= index < list size (Insertion into empty list or appending is forbidden)")
        
        node_after = self._get_node_at(index)
        
        self._insert_node_before(val, node_after)
    
    #Performance: O(n)
    #Why: Removal requires first finding the location using the O(n) traversal helper, dominating the O(1) removal step.
    def remove_element_at(self, index):
        if index < 0 or index >= self.size:
            raise IndexError("Invalid Index")

        node_to_remove = self._get_node_at(index)
        
        return self._delete_node(node_to_remove)
        
    #Performance: O(n) at worst case
    #Why: Accessing any element by index requires traversing the list, which uses the O(n) traversal helper.
    def get_element_at(self, index):
        if index < 0 or index >= self.size:
            raise IndexError("Invalid Index")

        node = self._get_node_at(index)
        return node.element
    
    #Performance: O(n)
    #Why: To generate the full string representation, it will have to iterate through every node, so it is linearly dependent on the number of elements.
    def __str__(self):
        linkedlist = "[ "
        if (self.size == 0): 
            return "[ ]"
        current = self.header.next
        while current is not self.trailer:
            linkedlist = linkedlist + str(current.element)
            if current is not self.trailer.prev:
                linkedlist = linkedlist + ", "
            current = current.next
        linkedlist = linkedlist + " ]"
        return linkedlist
    
    #Performance: O(1)
    #Why: One singular assignment is done to initialize the traversal pointer/variable to the first data node, which is always fixed.
    def __iter__(self):
        self._current = self.header.next
        return self
    
    #Performance: O(1)
    #Why: There is a fixed number of steps for checking the pointer's location, retrieving the element, and advancing the pointer by one reference.
    def __next__(self):
        if self._current is self.trailer:
            raise StopIteration
        element = self._current.element
        self._current = self._current.next
        return element

    #Performance: O(n)
    #Why: A new list is created by walking backwards from the trailer to the header, meaning every element is visited once.
    def __reversed__(self):
        reversed_list = Linked_List()
        current = self.trailer.prev
        while current is not self.header:
            reversed_list.append_element(current.element)
            current = current.prev
        return reversed_list
    
def test_case_result(name, result):
    if result: 
        print("PASS: " + name)
    else:
        print("FAIL: " + name)

if __name__ == '__main__':
    print("Linked List Test Cases")

    testList = Linked_List()
    test_case_result("Length returns 0 for an empty list", len(testList) == 0)
    test_case_result("String representation is '[ ]' for an empty list", str(testList) == "[ ]")

    testList.append_element(1)
    testList.append_element(2)
    testList.append_element(3)

    test_case_result("Length correctly reflects size (3) after element appends", len(testList) == 3)
    test_case_result("String representation is correct for multiple elements", str(testList) == "[ 1, 2, 3 ]")

    testList = Linked_List()
    testList.append_element('A')  
    testList.append_element('B')  

    test_case_result("Accessing index 0 returns the head element ('A')", testList.get_element_at(0) == 'A')

    try:
        testList.get_element_at(2) 
        test_case_result("Accessing index equal to length raises an IndexError", False)
    except IndexError:
        test_case_result("Accessing index equal to length raises an IndexError", True)
    except:
        test_case_result("Accessing index equal to length raises an IndexError (Wrong exception raised)", False) 
    
    testList = Linked_List()
    
    try:
        testList.insert_element_at('X', 0)
        test_case_result("Inserting element at index 0 into an empty list should raise IndexError", False)
    except IndexError:
        test_case_result("Inserting element at index 0 into an empty list should raise IndexError", True)
    
    testList.append_element('Y') 
    
    try:
        testList.insert_element_at('W', 0) 
        test_case_result("Inserting element at index 0 into non-empty list is allowed", True)
    except IndexError:
        test_case_result("Inserting element at index 0 into non-empty list is allowed", False)
    
    try:
        testList.insert_element_at('Z', 2) 
        test_case_result("Inserting element at index == size (2) raises an IndexError", False)
    except IndexError:
        test_case_result("Inserting element at index == size (2) raises an IndexError", True)
        
    test_case_result("Insertion results in correct list structure", str(testList) == "[ W, Y ]")
    
    testList = Linked_List()
    testList.append_element('A')
    testList.append_element('B')
    testList.rotate_left()

    test_case_result("Left rotation shifts the head to the tail correctly", str(testList) == "[ B, A ]" and len(testList) == 2)

    testList = Linked_List()
    testList.append_element(10)
    testList.append_element(20)
    testList.append_element(30)
    testList.append_element(40)
    testList.append_element(50)

    forward_iterate = []
    for val in testList:
        forward_iterate.append(val)
    test_case_result("Forward iteration visits elements in the correct order", forward_iterate == [10, 20, 30, 40, 50])

    reverse_iterate = []
    for val in reversed(testList):
        reverse_iterate.append(val)

    test_case_result("Reversed iteration visits elements in reverse order", reverse_iterate == [50, 40, 30, 20, 10])
    test_case_result("Original list remains unchanged after reversed() call", str(testList) == "[ 10, 20, 30, 40, 50 ]")
from Deque import Deque
from Linked_List import Linked_List

class Linked_List_Deque(Deque):

  def __init__(self):
    self.__list = Linked_List()

  def __str__(self):
    return str(self.__list)

  def __len__(self):
    return len(self.__list)
  
  # DO NOT CHANGE ANYTHING ABOVE THIS LINE
  
  #Performance: O(1)
  #Why: Inserts a new node before the first data node using the linked list's O(1) insert operation with direct access to header.next
  def push_front(self, val):
    first_node = self.__list.header.next
    self.__list._insert_node_before(val, first_node)

  #Performance: O(1)
  #Why: Deletes the first data node using the linked list's O(1) delete operation with direct access to header.next
  def pop_front(self):
    if len(self.__list) == 0:
      return None
    first_node = self.__list.header.next
    return self.__list._delete_node(first_node)

  #Performance: O(1)
  #Why: Directly accesses the first data node's element via header.next without any traversal
  def peek_front(self):
    if len(self.__list) == 0:
      return None
    return self.__list.header.next.element

  #Performance: O(1)
  #Why: Inserts a new node before the trailer sentinel using the linked list's O(1) insert operation with direct access to trailer
  def push_back(self, val):
    self.__list._insert_node_before(val, self.__list.trailer)

  #Performance: O(1)
  #Why: Deletes the last data node using the linked list's O(1) delete operation with direct access to trailer.prev
  def pop_back(self):
    if len(self.__list) == 0:
      return None
    remove_node = self.__list.trailer.prev
    return self.__list._delete_node(remove_node)

#Performance: O(1)
#Why: Directly accesses the last data node's element via trailer.prev without any traversal
  def peek_back(self):
    if len(self.__list) == 0:
      return None
    return self.__list.trailer.prev.element

# Unit tests make the main section unneccessary.
#if __name__ == '__main__':
#  pass

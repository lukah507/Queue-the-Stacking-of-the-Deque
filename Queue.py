from Deque_Generator import get_deque

class Queue:
  #Performance: O(1)
  #Why: Calls get_deque() which constructs either an Array_Deque or Linked_List_Deque, which both have O(1) initialization
  def __init__(self):
    self.__dq = get_deque()

  #Performance: O(n)
  #Why: Delegates to the underlying deque's __str__ method, which must iterate through all n elements to build the string representation
  def __str__(self):
    return str(self.__dq)
  
  #Performance: O(1)
  #Why: Delegates to the underlying deque's __len__ method, which returns the stored size value directly
  def __len__(self):
    return len(self.__dq)

  #Performance: O(1)
  #Why: Delegates to the underlying deque's push_back method, which performs a constant number of operations regardless of queue size
  def enqueue(self, val):
    self.__dq.push_back(val)

  #Performance: O(1)
  #Why: Delegates to the underlying deque's pop_front method, which performs a constant number of operations regardless of queue size
  def dequeue(self):
    return self.__dq.pop_front()
  
  #Performance: O(1)
  #Why: Delegates to the underlying deque's peek_front method, which directly accesses the front element without iteration
  def peek(self):
    return self.__dq.peek_front()

# Unit tests make the main section unneccessary.
#if __name__ == '__main__':
#  pass
  

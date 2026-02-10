from Deque import Deque

class Array_Deque(Deque):
  #Performance: O(1)
  #Why: Initializes a fixed number of instance variables with constant-time operations regardless of future deque size
  def __init__(self):
    self.__capacity = 1
    self.__contents = [None] * self.__capacity
    self.__front = 0
    self.__size = 0

  #Performance: O(n) 
  #Why: Must iterate through all n elements to build the string representation, with each element requiring a constant-time string conversion and concatenation
  def __str__(self):
    if self.__size == 0:
      return "[ ]"
    parts = []
    for i in range(self.__size):
      idx = (self.__front + i) % self.__capacity
      parts.append(str(self.__contents[idx]))
    return "[ " + ", ".join(parts) + " ]"

  #Performance: O(1)
  #Why: Returns the pre-computed size value stored in the instance variable, which is maintained with each push/pop operation
  def __len__(self):
    return self.__size
  
  #Performance: O(n) 
  #Why: Creates a new array of double capacity and copies all n existing elements to the new array in order, then resets the front pointer
  def __grow(self):
    new_capacity = self.__capacity * 2
    new_contents = [None] * new_capacity
    for i in range(self.__size):
      old_idx = (self.__front + i) % self.__capacity
      new_contents[i] = self.__contents[old_idx]
    self.__contents = new_contents
    self.__capacity = new_capacity
    self.__front = 0

  #Performance: O(1)
  #Why: Directly accesses and modifies the front index using modular arithmetic in constant time
  def push_front(self, val):
    if self.__size == self.__capacity:
      self.__grow()
    self.__front = (self.__front - 1) % self.__capacity
    self.__contents[self.__front] = val
    self.__size += 1

  #Performance: O(1)
  #Why: Performs a fixed number of operations including retrieval, cleanup, pointer update, size decrement that don't depend on deque size
  def pop_front(self):
    if self.__size == 0:
      return None
    val = self.__contents[self.__front]
    self.__contents[self.__front] = None
    self.__front = (self.__front + 1) % self.__capacity
    self.__size -= 1
    return val

  #Performance: O(1)
  #Why: Accesses the array at the front index and returns the value without any iteration or modification
  def peek_front(self):
    if self.__size == 0:
      return None
    return self.__contents[self.__front]

  #Performance: O(1)
  #Why: After potential grow operation, performs a fixed number of operations (calculate back index, assignment, size increment) regardless of deque size
  def push_back(self, val):
    if self.__size == self.__capacity:
      self.__grow()
    back_idx = (self.__front + self.__size) % self.__capacity
    self.__contents[back_idx] = val
    self.__size += 1
  
  #Performance: O(1)
  #Why: Performs a fixed number of operations (calculate back index, retrieval, cleanup, size decrement) that don't depend on deque size
  def pop_back(self):
    if self.__size == 0:
      return None
    back_idx = (self.__front + self.__size - 1) % self.__capacity
    val = self.__contents[back_idx]
    self.__contents[back_idx] = None
    self.__size -= 1
    return val

  #Performance: O(1)
  #Why: Calculates the back index using modular arithmetic and returns the value at that index without any iteration
  def peek_back(self):
    if self.__size == 0:
      return None
    back_idx = (self.__front + self.__size - 1) % self.__capacity
    return self.__contents[back_idx]

# No main section is necessary. Unit tests take its place.
#if __name__ == '__main__':
#  pass

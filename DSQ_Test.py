import unittest
from Deque_Generator import get_deque, LL_DEQUE_TYPE, ARR_DEQUE_TYPE
from Stack import Stack
from Queue import Queue

class DSQTester(unittest.TestCase):
  
  def setUp(self):
    self.__deque = get_deque()
    self.__stack = Stack()
    self.__queue = Queue()

  def test_deques_empty_and_peek_pop_behaviour(self):
    for dtype in (LL_DEQUE_TYPE, ARR_DEQUE_TYPE):
      with self.subTest(deque_type=dtype):
        dq = get_deque(dtype)
        self.assertEqual(len(dq), 0, "empty deque should have length 0")
        self.assertEqual(str(dq), "[ ]", "empty deque string must be '[ ]'")
        self.assertIsNone(dq.peek_front(), "peek_front on empty deque should return None")
        self.assertIsNone(dq.peek_back(), "peek_back on empty deque should return None")
        self.assertIsNone(dq.pop_front(), "pop_front on empty deque should return None")
        self.assertIsNone(dq.pop_back(), "pop_back on empty deque should return None")

  def test_deques_push_pop_mix(self):
    for dtype in (LL_DEQUE_TYPE, ARR_DEQUE_TYPE):
      with self.subTest(deque_type=dtype):
        dq = get_deque(dtype)

        dq.push_back(10)
        dq.push_back(20)
        dq.push_front(5)
        self.assertEqual(len(dq), 3)
        self.assertEqual(str(dq), "[ 5, 10, 20 ]")

        self.assertEqual(dq.peek_front(), 5)
        self.assertEqual(dq.peek_back(), 20)

        self.assertEqual(dq.pop_front(), 5)
        self.assertEqual(dq.pop_back(), 20)
        self.assertEqual(len(dq), 1)
        self.assertEqual(str(dq), "[ 10 ]")

        dq.push_front(1)   # [1, 10]
        dq.push_back(100)  # [1, 10, 100]
        self.assertEqual(str(dq), "[ 1, 10, 100 ]")

        self.assertEqual(dq.pop_front(), 1)
        self.assertEqual(dq.pop_front(), 10)
        self.assertEqual(dq.pop_front(), 100)
        self.assertEqual(len(dq), 0)
        self.assertEqual(str(dq), "[ ]")

  def test_deques_many_operations_stability(self):
    for dtype in (LL_DEQUE_TYPE, ARR_DEQUE_TYPE):
      with self.subTest(deque_type=dtype):
        dq = get_deque(dtype)
        for i in range(10):
          dq.push_back(i)
        self.assertEqual(str(dq), "[ " + ", ".join(str(x) for x in range(10)) + " ]")
        self.assertEqual(len(dq), 10)

        collected = []
        for _ in range(10):
          collected.append(dq.pop_back())
        self.assertEqual(collected, list(range(9, -1, -1)))
        for v in collected:
          dq.push_back(v)
        expected = collected
        self.assertEqual(len(dq), len(expected))
        self.assertEqual(str(dq), "[ " + ", ".join(str(x) for x in expected) + " ]")

        for _ in range(len(dq)):
          dq.pop_front()
        self.assertEqual(len(dq), 0)
        self.assertEqual(str(dq), "[ ]")

  def test_stack_push_pop_peek_and_len(self):
    s = self.__stack
    self.assertTrue(callable(getattr(s, 'push', None)), "Stack must have push()")
    self.assertTrue(callable(getattr(s, 'pop', None)), "Stack must have pop()")

    s.push(1)
    s.push(2)
    s.push(3)
    self.assertEqual(s.pop(), 3)
    self.assertEqual(s.pop(), 2)
    self.assertEqual(s.pop(), 1)
    self.assertIsNone(s.pop())

    s.push('a')
    if callable(getattr(s, 'peek', None)):
      self.assertEqual(s.peek(), 'a')
      self.assertEqual(len(s), 1)
    self.assertEqual(s.pop(), 'a')
    self.assertEqual(len(s), 0)

  def test_queue_enqueue_dequeue_peek_and_len(self):
    q = self.__queue
    enqueue = getattr(q, 'enqueue', None) or getattr(q, 'push', None) or getattr(q, 'push_back', None)
    dequeue = getattr(q, 'dequeue', None) or getattr(q, 'pop', None) or getattr(q, 'pop_front', None)
    peek = getattr(q, 'peek', None) or getattr(q, 'peek_front', None)

    self.assertTrue(callable(enqueue), "Queue must expose an enqueue-like method (enqueue/push/push_back)")
    self.assertTrue(callable(dequeue), "Queue must expose a dequeue-like method (dequeue/pop/pop_front)")

    enqueue('x')
    enqueue('y')
    enqueue('z')
    self.assertEqual(dequeue(), 'x')
    self.assertEqual(dequeue(), 'y')
    self.assertEqual(dequeue(), 'z')
    self.assertIsNone(dequeue())

    enqueue(10); enqueue(20)
    if callable(peek):
      self.assertEqual(peek(), 10)
      self.assertEqual(len(q), 2)
    self.assertEqual(dequeue(), 10)
    self.assertEqual(dequeue(), 20)
    self.assertEqual(len(q), 0)

if __name__ == '__main__':
  unittest.main()


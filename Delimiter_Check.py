import sys # for sys.argv, the command-line arguments
from Stack import Stack

OPENING_DELIMITERS = '([{'
CLOSING_DELIMITERS = '}])'
DELIMITER_PAIRS = {
    ')': '(',
    ']': '[',
    '}': '{'
}

#Performance: O(n)
#Why: Must iterate through all n characters in the file content once, performing O(1) stack operations (push/pop) for each delimiter character encountered
def delimiter_check(filename):
  delimiter_stack = Stack()

  try:
    with open(filename, 'r') as file:
      content = file.read()
  except FileNotFoundError:
    return False
  
  for char in content:
    if char in OPENING_DELIMITERS:
      delimiter_stack.push(char)
    elif char in CLOSING_DELIMITERS:
      if len(delimiter_stack) == 0:
        return False
      if delimiter_stack.pop() != DELIMITER_PAIRS[char]:
        return False
  
  return len(delimiter_stack) == 0

if __name__ == '__main__':
  # The list sys.argv contains everything the user typed on the command 
  # line after the word python. For example, if the user types
  # python Delimiter_Check.py file_to_check.py
  # then printing the contents of sys.argv shows
  # ['Delimiter_Check.py', 'file_to_check.py']
  if len(sys.argv) < 2:
    # This means the user did not provide the filename to check.
    # Show the correct usage.
    print('Usage: python Delimiter_Check.py file_to_check.py')
  else:
    if delimiter_check(sys.argv[1]):
      print('The file contains balanced delimiters.')
    else:
      print('The file contains IMBALANCED DELIMITERS.')




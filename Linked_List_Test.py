import unittest
from Linked_List import Linked_List

class Linked_List_Test(unittest.TestCase):
    def setUp(self):
        self.lst = Linked_List()
    
    def test_0_1_empty_string(self):
        """The string representation of an empty list should be "[ ]"."""
        self.assertEqual("[ ]", str(self.lst))
    
    def test_0_2_empty_length(self):
        """The length of an empty list should be 0."""
        self.assertEqual(0, len(self.lst))
    
    def test_0_3_empty_insert_index_0_raise(self):
        """Attempting to insert at index 0 of an empty list should raise an IndexError. After raising the error, the list should be unmodified with a string representation of "[ ]" and a length of 0."""
        with self.assertRaises(IndexError):
            self.lst.insert_element_at("Data", 0)
        self.assertEqual("[ ]", str(self.lst))
        self.assertEqual(0, len(self.lst))
    
    def test_0_4_empty_remove_index_0_raise(self):
        """Attempting to remove at index 0 of an empty list should raise an IndexError. After raising the error, the list should be unmodified with a string representation of "[ ]" and a length of 0."""
        with self.assertRaises(IndexError):
            self.lst.remove_element_at(0)
        self.assertEqual("[ ]", str(self.lst))
        self.assertEqual(0, len(self.lst))
    
    def test_0_5_empty_get_index_0_raise(self):
        """Attempting to get at index 0 of an empty list should raise an IndexError. After raising the error, the list should be unmodified with a string representation of "[ ]" and a length of 0."""
        with self.assertRaises(IndexError):
            self.lst.get_element_at(0)
        self.assertEqual("[ ]", str(self.lst))
        self.assertEqual(0, len(self.lst))
    
    def test_0_6_empty_iterator(self):
        """A for loop that iterates over an empty list should cycle zero times."""
        for _ in self.lst:
            self.fail("Body of for loop on empty list incorrectly executed.")
    
    def test_0_7_empty_rotate(self):
        """Rotating an empty list should produce no effect. No exception should be rasied, and the list should be unmodified with a string representation of "[ ]" and a length of 0."""
        self.lst.rotate_left()
        self.assertEqual("[ ]", str(self.lst))
        self.assertEqual(0, len(self.lst))
    
    def test_0_8_empty_reversed(self):
        """Reversing an empty list should return an empty list. No exception should be rasied, and the both the original list and the reversed list should be have a string representation of "[ ]" and a length of 0."""
        rev = reversed(self.lst)
        self.assertEqual("[ ]", str(self.lst))
        self.assertEqual(0, len(self.lst))
        self.assertEqual("[ ]", str(rev))
        self.assertEqual(0, len(rev))
    
    def test_1_1_first_append_str(self):
        """After appending the string "Data" the string representation should be "[ Data ]"."""
        self.lst.append_element("Data")
        self.assertEqual("[ Data ]", str(self.lst))
    
    def test_1_2_first_append_len(self):
        """After appending the string "Data" the length should be 1."""
        self.lst.append_element("Data")
        self.assertEqual(1, len(self.lst))
    
    def test_1_3_first_append_get_index_0(self):
        """After appending the string "Data" get_element_at(0) should return the string "Data" and the list should be unmodified with a string representation of "[ Data ]" and a length of 1."""
        self.lst.append_element("Data")
        self.assertEqual("Data", self.lst.get_element_at(0))
        self.assertEqual("[ Data ]", str(self.lst))
        self.assertEqual(1, len(self.lst))
    
    def test_1_4_first_append_remove_index_0(self):
        """After appending the string "Data" remove_element_at(0) should return the string "Data" and the list should change with a string representation of "[ ]" and a length of 0."""
        self.lst.append_element("Data")
        self.assertEqual("Data", self.lst.remove_element_at(0))
        self.assertEqual("[ ]", str(self.lst))
        self.assertEqual(0, len(self.lst))
    
    def test_1_5_first_append_insert_index_1(self):
        """After appending the string "Data" insert_element_at("Data", 1) should raise an IndexError and the list should be unmodified with a string representation of "[ Data ]" and a length of 1."""
        self.lst.append_element("Data")
        with self.assertRaises(IndexError):
            self.lst.insert_element_at("Data", 1)
        self.assertEqual("[ Data ]", str(self.lst))
        self.assertEqual(1, len(self.lst))
    
    def test_1_6_first_append_get_index_1(self):
        """After appending the string "Data" get_element_at(1) should raise an IndexError and the list should be unmodified with a string representation of "[ Data ]" and a length of 1."""
        self.lst.append_element("Data")
        with self.assertRaises(IndexError):
            self.lst.get_element_at(1)
        self.assertEqual("[ Data ]", str(self.lst))
        self.assertEqual(1, len(self.lst))
    
    def test_1_7_first_append_remove_index_1(self):
        """After appending the string "Data" remove_element_at(1) should raise an IndexError and the list should be unmodified with a string representation of "[ Data ]" and a length of 1."""
        self.lst.append_element("Data")
        with self.assertRaises(IndexError):
            self.lst.remove_element_at(1)
        self.assertEqual("[ Data ]", str(self.lst))
        self.assertEqual(1, len(self.lst))
    
    def test_1_8_one_iterator(self):
        """After appending the string "Data" a for loop that iterates over the list should cycle one time assigning the value "Data" to the loop's control variable. After the loop breaks, the list should be unmodified with a string representation of "[ Data ]" and a length of 1."""
        self.lst.append_element("Data")
        count = 0
        for val in self.lst:
            self.assertEqual("Data", val)
            count = count + 1
        self.assertEqual(1, count)
        self.assertEqual("[ Data ]", str(self.lst))
    
    def test_1_9_one_rotate_left(self):
        """After appending the string "Data" rotate_left() should have no effect. The list should be unmodified with a string representation of "[ Data ]" and a length of 1."""
        self.lst.append_element("Data")
        self.lst.rotate_left()
        self.assertEqual(1, len(self.lst))
        self.assertEqual("[ Data ]", str(self.lst))
    
    def test_1_10_one_reversed(self):
        """After appending the string "Data" reversed(list_object) should return a new list with only the value "Data". Both the original list and the reversed list should have a string representation of "[ Data ]" and a length of 1."""
        self.lst.append_element("Data")
        other = reversed(self.lst)
        self.assertEqual(1, len(self.lst))
        self.assertEqual("[ Data ]", str(self.lst))
        self.assertEqual(1, len(other))
        self.assertEqual("[ Data ]", str(other))
    
    def test_2_1_add_tail_to_one_str(self):
        """After appending "Data" followed by appending "Structures", the string representation of the list should be "[ Data, Structures ]"."""
        self.lst.append_element("Data")
        self.lst.append_element("Structures")
        self.assertEqual('[ Data, Structures ]', str(self.lst))
    
    def test_2_2_add_tail_to_one_len(self):
        """After appending "Data" followed by appending "Structures", the length of the list should be 2."""
        self.lst.append_element("Data")
        self.lst.append_element("Structures")
        self.assertEqual(2, len(self.lst))
    
    def test_2_3_add_tail_to_one_get_index_0(self):
        """After appending "Data" followed by appending "Structures", get_element_at(0) should return "Data", and the list should be unchanged with a string representation of "[ Data, Structures ]" and a length of 2."""
        self.lst.append_element("Data")
        self.lst.append_element("Structures")
        self.assertEqual("Data", self.lst.get_element_at(0))
        self.assertEqual("[ Data, Structures ]", str(self.lst))
        self.assertEqual(2, len(self.lst))
    
    def test_2_4_add_tail_to_one_get_index_1(self):
        """After appending "Data" followed by appending "Structures", get_element_at(1) should return "Structures", and the list should be unchanged with a string representation of "[ Data, Structures ]" and a length of 2."""
        self.lst.append_element("Data")
        self.lst.append_element("Structures")
        self.assertEqual("Structures", self.lst.get_element_at(1))
        self.assertEqual("[ Data, Structures ]", str(self.lst))
        self.assertEqual(2, len(self.lst))
    
    def test_2_5_add_tail_to_one_get_index_2(self):
        """After appending "Data" followed by appending "Structures", get_element_at(2) should raise an IndexError, and the list should be unchanged with a string representation of "[ Data, Structures ]" and a length of 2."""
        self.lst.append_element("Data")
        self.lst.append_element("Structures")
        with self.assertRaises(IndexError):
            self.lst.get_element_at(2)
        self.assertEqual("[ Data, Structures ]", str(self.lst))
        self.assertEqual(2, len(self.lst))
    
    def test_2_6_add_tail_to_one_remove_index_0(self):
        """After appending "Data" followed by appending "Structures", remove_element_at(0) should return "Data", and the list should change with a string representation of "[ Structures ]" and a length of 1."""
        self.lst.append_element("Data")
        self.lst.append_element("Structures")
        self.assertEqual("Data", self.lst.remove_element_at(0))
        self.assertEqual("[ Structures ]", str(self.lst))
        self.assertEqual(1, len(self.lst))
    
    def test_2_7_add_tail_to_one_remove_index_1(self):
        """After appending "Data" followed by appending "Structures", remove_element_at(1) should return "Structures", and the list should change with a string representation of "[ Data ]" and a length of 1."""
        self.lst.append_element("Data")
        self.lst.append_element("Structures")
        self.assertEqual("Structures", self.lst.remove_element_at(1))
        self.assertEqual("[ Data ]", str(self.lst))
        self.assertEqual(1, len(self.lst))
    
    def test_2_8_add_tail_to_one_remove_index_2(self):
        """After appending "Data" followed by appending "Structures", remove_element_at(2) should raise an IndexError, and the list should be unchanged with a string representation of "[ Data, Structures ]" and a length of 2."""
        self.lst.append_element("Data")
        self.lst.append_element("Structures")
        with self.assertRaises(IndexError):
            self.lst.remove_element_at(2)
        self.assertEqual("[ Data, Structures ]", str(self.lst))
        self.assertEqual(2, len(self.lst))
    
    def test_2_9_add_tail_to_one_rotate_left(self):
        """After appending "Data" followed by appending "Structures", rotate_left should modify the list so that it has a string representation of "[ Structures, Data ]" and a length of 2."""
        self.lst.append_element("Data")
        self.lst.append_element("Structures")
        self.lst.rotate_left()
        self.assertEqual("[ Structures, Data ]", str(self.lst))
        self.assertEqual(2, len(self.lst))
    
    def test_2_10_add_tail_to_one_reversed(self):
        """After appending "Data" followed by appending "Structures", reversed(list_object) should return a new list object with a string representation of "[ Structures, Data ]" and a length of 2. The original list should be unmodified with a string representation of "[ Data, Structures ]" and a length of 2."""
        self.lst.append_element("Data")
        self.lst.append_element("Structures")
        other = reversed(self.lst)
        self.assertEqual("[ Data, Structures ]", str(self.lst))
        self.assertEqual(2, len(self.lst))
        self.assertEqual("[ Structures, Data ]", str(other))
        self.assertEqual(2, len(other))
    
    def test_2_11_add_tail_to_one_iterator(self):
        """After appending "Data" followed by appending "Structures", a for loop that iterates over the list should cycle two times with the control variable assigned the string "Data" on the first cycle and "Structures" on the second cycle. After the loop terminates, the list should be unmodified with a string representation of "[ Data, Structures ]" and a length of 2."""
        self.lst.append_element("Data")
        self.lst.append_element("Structures")
        strs = ["Data","Structures"]
        count = 0
        for val in self.lst:
            self.assertEqual(strs[count], val)
            count = count + 1
        self.assertEqual(2, count)
        self.assertEqual("[ Data, Structures ]", str(self.lst))
        self.assertEqual(2, len(self.lst))
    
    def test_2_12_add_head_to_one_str(self):
        """After appending "Data" followed by inserting "Big" at index 0, the string representation of the list should be "[ Big, Data ]"."""
        self.lst.append_element("Data")
        self.lst.insert_element_at("Big", 0)
        self.assertEqual('[ Big, Data ]', str(self.lst))
    
    def test_2_13_add_head_to_one_len(self):
        """After appending "Data" followed by inserting "Big" at index 0, the list should have length 2."""
        self.lst.append_element("Data")
        self.lst.insert_element_at("Big", 0)
        self.assertEqual(2, len(self.lst))
    
    def test_2_14_add_head_to_one_get_index_0(self):
        """After appending "Data" followed by inserting "Big" at index 0, get_element_at(0) should return "Big" and the list should be unmodified with a string representation of "[ Big, Data ]" and a length of 2."""
        self.lst.append_element("Data")
        self.lst.insert_element_at("Big", 0)
        self.assertEqual("Big", self.lst.get_element_at(0))
        self.assertEqual("[ Big, Data ]", str(self.lst))
        self.assertEqual(2, len(self.lst))
    
    def test_2_15_add_head_to_one_get_index_1(self):
        """After appending "Data" followed by inserting "Big" at index 0, get_element_at(1) should return "Data" and the list should be unmodified with a string representation of "[ Big, Data ]" and a length of 2."""
        self.lst.append_element("Data")
        self.lst.insert_element_at("Big", 0)
        self.assertEqual("Data", self.lst.get_element_at(1))
        self.assertEqual("[ Big, Data ]", str(self.lst))
        self.assertEqual(2, len(self.lst))
    
    def test_2_16_add_head_to_one_get_index_2(self):
        """After appending "Data" followed by inserting "Big" at index 0, get_element_at(2) should raise an IndexError and the list should be unmodified with a string representation of "[ Big, Data ]" and a length of 2."""
        self.lst.append_element("Data")
        self.lst.insert_element_at("Big", 0)
        with self.assertRaises(IndexError):
            self.lst.get_element_at(2)
        self.assertEqual("[ Big, Data ]", str(self.lst))
        self.assertEqual(2, len(self.lst))
    
    def test_2_17_add_head_to_one_remove_index_0(self):
        """After appending "Data" followed by inserting "Big" at index 0, remove_element_at(0) should return "Big" and the list should change with a string representation of "[ Data ]" and a length of 1."""
        self.lst.append_element("Data")
        self.lst.insert_element_at("Big", 0)
        self.assertEqual("Big", self.lst.remove_element_at(0))
        self.assertEqual("[ Data ]", str(self.lst))
        self.assertEqual(1, len(self.lst))
    
    def test_2_18_add_head_to_one_remove_index_1(self):
        """After appending "Data" followed by inserting "Big" at index 0, remove_element_at(1) should return "Data" and the list should change with a string representation of "[ Big ]" and a length of 1."""
        self.lst.append_element("Data")
        self.lst.insert_element_at("Big", 0)
        self.assertEqual("Data", self.lst.remove_element_at(1))
        self.assertEqual("[ Big ]", str(self.lst))
        self.assertEqual(1, len(self.lst))
    
    def test_2_19_add_head_to_one_remove_index_2(self):
        """After appending "Data" followed by inserting "Big" at index 0, remove_element_at(2) should raise an IndexError and the list should be unmodified with a string representation of "[ Big, Data ]" and a length of 2."""
        self.lst.append_element("Data")
        self.lst.insert_element_at("Big", 0)
        with self.assertRaises(IndexError):
            self.lst.remove_element_at(2)
        self.assertEqual("[ Big, Data ]", str(self.lst))
        self.assertEqual(2, len(self.lst))
    
    def test_2_20_add_head_to_one_rotate_left(self):
        """After appending "Data" followed by inserting "Big" at index 0, rotate_left should modify the list so that it has a string representation of "[ Data, Big ]" and a length of 2."""
        self.lst.append_element("Data")
        self.lst.insert_element_at("Big", 0)
        self.lst.rotate_left()
        self.assertEqual("[ Data, Big ]", str(self.lst))
        self.assertEqual(2, len(self.lst))
    
    def test_2_21_add_head_to_one_reversed(self):
        """After appending "Data" followed by inserting "Big" at index 0, reversed(list_object) should return a new list with a string representation of "[ Data, Big ]" and a length of 2. The original list should be unmodified with a string representation of "[ Big, Data ]" and a length of 2."""
        self.lst.append_element("Data")
        self.lst.insert_element_at("Big", 0)
        other = reversed(self.lst)
        self.assertEqual("[ Big, Data ]", str(self.lst))
        self.assertEqual(2, len(self.lst))
        self.assertEqual("[ Data, Big ]", str(other))
        self.assertEqual(2, len(other))
    
    def test_2_22_add_head_to_one_iterator(self):
        """After appending "Data" followed by inserting "Big" at index 0, a for loop that iterates over the list should cycle two times with the control variable assigned the string "Big" on the first cycle and "Data" on the second cycle. After the loop terminates, the list should be unmodified with a string representation of "[ Big, Data ]" and a length of 2."""
        self.lst.append_element("Data")
        self.lst.insert_element_at("Big", 0)
        strs = ["Big","Data"]
        count = 0
        for val in self.lst:
            self.assertEqual(strs[count], val)
            count = count + 1
        self.assertEqual(2, count)
        self.assertEqual("[ Big, Data ]", str(self.lst))
        self.assertEqual(2, len(self.lst))
    
    def test_3_1_1_add_tail_to_two_str(self):
        """After appending "Data" followed by appending "Structures" followed by appending "Rocks", the string representation of the list should be "[ Data, Structures, Rocks ]"."""
        self.lst.append_element("Data")
        self.lst.append_element("Structures")
        self.lst.append_element("Rocks")
        self.assertEqual('[ Data, Structures, Rocks ]', str(self.lst))
    
    def test_3_1_2_add_tail_to_two_len(self):
        """After appending "Data" followed by appending "Structures" followed by appending "Rocks" the length of the list should be 3."""
        self.lst.append_element("Data")
        self.lst.append_element("Structures")
        self.lst.append_element("Rocks")
        self.assertEqual(3, len(self.lst))
    
    def test_3_1_3_add_tail_to_two_get_index_0(self):
        """After appending "Data" followed by appending "Structures" followed by appending "Rocks", get_element_at(0) should return "Data", and the list should be unchanged with a string representation of "[ Data, Structures, Rocks ]" and a length of 3."""
        self.lst.append_element("Data")
        self.lst.append_element("Structures")
        self.lst.append_element("Rocks")
        self.assertEqual("Data", self.lst.get_element_at(0))
        self.assertEqual("[ Data, Structures, Rocks ]", str(self.lst))
        self.assertEqual(3, len(self.lst))
    
    def test_3_1_4_add_tail_to_two_get_index_1(self):
        """After appending "Data" followed by appending "Structures" followed by appending "Rocks", get_element_at(1) should return "Structures", and the list should be unchanged with a string representation of "[ Data, Structures, Rocks ]" and a length of 3."""
        self.lst.append_element("Data")
        self.lst.append_element("Structures")
        self.lst.append_element("Rocks")
        self.assertEqual("Structures", self.lst.get_element_at(1))
        self.assertEqual("[ Data, Structures, Rocks ]", str(self.lst))
        self.assertEqual(3, len(self.lst))
    
    def test_3_1_5_add_tail_to_two_get_index_2(self):
        """After appending "Data" followed by appending "Structures" followed by appending "Rocks", get_element_at(2) should return "Rocks", and the list should be unchanged with a string representation of "[ Data, Structures, Rocks ]" and a length of 3."""
        self.lst.append_element("Data")
        self.lst.append_element("Structures")
        self.lst.append_element("Rocks")
        self.assertEqual("Rocks", self.lst.get_element_at(2))
        self.assertEqual("[ Data, Structures, Rocks ]", str(self.lst))
        self.assertEqual(3, len(self.lst))

    
    
    def test_3_1_6_add_tail_to_two_get_index_3(self):
        """After appending "Data" followed by appending "Structures" followed by appending "Rocks", get_element_at(3) should raise an IndexError, and the list should be unchanged with a string representation of "[ Data, Structures, Rocks ]" and a length of 3."""
        self.lst.append_element("Data")
        self.lst.append_element("Structures")
        self.lst.append_element("Rocks")
        with self.assertRaises(IndexError):
            self.lst.get_element_at(3)
        self.assertEqual("[ Data, Structures, Rocks ]", str(self.lst))
        self.assertEqual(3, len(self.lst))
    
    def test_3_1_7_add_tail_to_two_remove_index_0(self):
        """After appending "Data" followed by appending "Structures" followed by appending "Rocks", remove_element_at(0) should return "Data", and the list should change with a string representation of "[ Structures, Rocks ]" and a length of 2."""
        self.lst.append_element("Data")
        self.lst.append_element("Structures")
        self.lst.append_element("Rocks")
        self.assertEqual("Data", self.lst.remove_element_at(0))
        self.assertEqual("[ Structures, Rocks ]", str(self.lst))
        self.assertEqual(2, len(self.lst))
    
    def test_3_1_8_add_tail_to_two_remove_index_1(self):
        """After appending "Data" followed by appending "Structures" followed by appending "Rocks", remove_element_at(1) should return "Structures", and the list should change with a string representation of "[ Data, Rocks ]" and a length of 2."""
        self.lst.append_element("Data")
        self.lst.append_element("Structures")
        self.lst.append_element("Rocks")
        self.assertEqual("Structures", self.lst.remove_element_at(1))
        self.assertEqual("[ Data, Rocks ]", str(self.lst))
        self.assertEqual(2, len(self.lst))
    
    def test_3_1_9_add_tail_to_two_remove_index_2(self):
        """After appending "Data" followed by appending "Structures" followed by appending "Rocks", remove_element_at(2) should return "Rocks", and the list should change with a string representation of "[ Data, Structures ]" and a length of 2."""
        self.lst.append_element("Data")
        self.lst.append_element("Structures")
        self.lst.append_element("Rocks")
        self.assertEqual("Rocks", self.lst.remove_element_at(2))
        self.assertEqual("[ Data, Structures ]", str(self.lst))
        self.assertEqual(2, len(self.lst))
    
    def test_3_1_10_add_tail_to_two_remove_index_3(self):
        """After appending "Data" followed by appending "Structures" followed by appending "Rocks", remove_element_at(3) should raise an IndexError, and the list should be unchanged with a string representation of "[ Data, Structures, Rocks ]" and a length of 3."""
        self.lst.append_element("Data")
        self.lst.append_element("Structures")
        self.lst.append_element("Rocks")
        with self.assertRaises(IndexError):
            self.lst.remove_element_at(3)
        self.assertEqual("[ Data, Structures, Rocks ]", str(self.lst))
        self.assertEqual(3, len(self.lst))
    
    def test_3_1_11_add_tail_to_two_rotate_left(self):
        """After appending "Data" followed by appending "Structures" followed by appending "Rocks", rotate_left should modify the list so that it has a string representation of "[ Structures, Rocks, Data ]" and a length of 3."""
        self.lst.append_element("Data")
        self.lst.append_element("Structures")
        self.lst.append_element("Rocks")
        self.lst.rotate_left()
        self.assertEqual("[ Structures, Rocks, Data ]", str(self.lst))
        self.assertEqual(3, len(self.lst))
    
    def test_3_1_12_add_tail_to_two_reversed(self):
        """After appending "Data" followed by appending "Structures" followed by appending "Rocks", reversed(list_object) should return a new list object with a string representation of "[ Rocks, Structures, Data ]" and a length of 3. The original list should be unmodified with a string representation of "[ Data, Structures, Rocks ]" and a length of 3."""
        self.lst.append_element("Data")
        self.lst.append_element("Structures")
        self.lst.append_element("Rocks")
        other = reversed(self.lst)
        self.assertEqual("[ Data, Structures, Rocks ]", str(self.lst))
        self.assertEqual(3, len(self.lst))
        self.assertEqual("[ Rocks, Structures, Data ]", str(other))
        self.assertEqual(3, len(other))
    
    def test_3_1_13_add_tail_to_two_iterator(self):
        """After appending "Data" followed by appending "Structures" followed by appending "Rocks", a for loop that iterates over the list should cycle three times with the control variable assigned the string "Data" on the first cycle, "Structures" on the second cycle, and "Rocks" on the third cycle. After the loop terminates, the list should be unmodified with a string representation of "[ Data, Structures, Rocks ]" and a length of 3."""
        self.lst.append_element("Data")
        self.lst.append_element("Structures")
        self.lst.append_element("Rocks")
        strs = ["Data","Structures","Rocks"]
        count = 0
        for val in self.lst:
            self.assertEqual(strs[count], val)
            count = count + 1
        self.assertEqual(3, count)
        self.assertEqual("[ Data, Structures, Rocks ]", str(self.lst))
        self.assertEqual(3, len(self.lst))
    
    def test_3_2_1_add_head_to_two_str(self):
        """After appending "Structures" followed by appending "Rocks" followed by inserting "Data" at index 0, the string representation of the list should be "[ Data, Structures, Rocks ]"."""
        self.lst.append_element("Structures")
        self.lst.append_element("Rocks")
        self.lst.insert_element_at("Data",0)
        self.assertEqual('[ Data, Structures, Rocks ]', str(self.lst))
    
    def test_3_2_2_add_head_to_two_len(self):
        """After appending "Structures" followed by appending "Rocks" followed by inserting "Data" at index 0, the length of the list should be 3."""
        self.lst.append_element("Structures")
        self.lst.append_element("Rocks")
        self.lst.insert_element_at("Data",0)
        self.assertEqual(3, len(self.lst))
    
    def test_3_2_3_add_head_to_two_get_index_0(self):
        """After appending "Structures" followed by appending "Rocks" followed by inserting "Data" at index 0, get_element_at(0) should return "Data", and the list should be unchanged with a string representation of "[ Data, Structures, Rocks ]" and a length of 3."""
        self.lst.append_element("Structures")
        self.lst.append_element("Rocks")
        self.lst.insert_element_at("Data",0)
        self.assertEqual("Data", self.lst.get_element_at(0))
        self.assertEqual("[ Data, Structures, Rocks ]", str(self.lst))
        self.assertEqual(3, len(self.lst))
    
    def test_3_2_4_add_head_to_two_get_index_1(self):
        """After appending "Structures" followed by appending "Rocks" followed by inserting "Data" at index 0, get_element_at(1) should return "Structures", and the list should be unchanged with a string representation of "[ Data, Structures, Rocks ]" and a length of 3."""
        self.lst.append_element("Structures")
        self.lst.append_element("Rocks")
        self.lst.insert_element_at("Data",0)
        self.assertEqual("Structures", self.lst.get_element_at(1))
        self.assertEqual("[ Data, Structures, Rocks ]", str(self.lst))
        self.assertEqual(3, len(self.lst))
    
    def test_3_2_5_add_head_to_two_get_index_2(self):
        """After appending "Structures" followed by appending "Rocks" followed by inserting "Data" at index 0, get_element_at(2) should return "Rocks", and the list should be unchanged with a string representation of "[ Data, Structures, Rocks ]" and a length of 3."""
        self.lst.append_element("Structures")
        self.lst.append_element("Rocks")
        self.lst.insert_element_at("Data",0)
        self.assertEqual("Rocks", self.lst.get_element_at(2))
        self.assertEqual("[ Data, Structures, Rocks ]", str(self.lst))
        self.assertEqual(3, len(self.lst))
    
    def test_3_2_6_add_head_to_two_get_index_3(self):
        """After appending "Structures" followed by appending "Rocks" followed by inserting "Data" at index 0, get_element_at(3) should raise an IndexError, and the list should be unchanged with a string representation of "[ Data, Structures, Rocks ]" and a length of 3."""
        self.lst.append_element("Structures")
        self.lst.append_element("Rocks")
        self.lst.insert_element_at("Data",0)
        with self.assertRaises(IndexError):
            self.lst.get_element_at(3)
        self.assertEqual("[ Data, Structures, Rocks ]", str(self.lst))
        self.assertEqual(3, len(self.lst))
    
    def test_3_2_7_add_head_to_two_remove_index_0(self):
        """After appending "Structures" followed by appending "Rocks" followed by inserting "Data" at index 0, remove_element_at(0) should return "Data", and the list should change with a string representation of "[ Structures, Rocks ]" and a length of 2."""
        self.lst.append_element("Structures")
        self.lst.append_element("Rocks")
        self.lst.insert_element_at("Data",0)
        self.assertEqual("Data", self.lst.remove_element_at(0))
        self.assertEqual("[ Structures, Rocks ]", str(self.lst))
        self.assertEqual(2, len(self.lst))
    
    def test_3_2_8_add_head_to_two_remove_index_1(self):
        """After appending "Structures" followed by appending "Rocks" followed by inserting "Data" at index 0, remove_element_at(1) should return "Structures", and the list should change with a string representation of "[ Data, Rocks ]" and a length of 2."""
        self.lst.append_element("Structures")
        self.lst.append_element("Rocks")
        self.lst.insert_element_at("Data",0)
        self.assertEqual("Structures", self.lst.remove_element_at(1))
        self.assertEqual("[ Data, Rocks ]", str(self.lst))
        self.assertEqual(2, len(self.lst))
    
    def test_3_2_9_add_head_to_two_remove_index_2(self):
        """After appending "Structures" followed by appending "Rocks" followed by inserting "Data" at index 0, remove_element_at(2) should return "Rocks", and the list should change with a string representation of "[ Data, Structures ]" and a length of 2."""
        self.lst.append_element("Structures")
        self.lst.append_element("Rocks")
        self.lst.insert_element_at("Data",0)
        self.assertEqual("Rocks", self.lst.remove_element_at(2))
        self.assertEqual("[ Data, Structures ]", str(self.lst))
        self.assertEqual(2, len(self.lst))
    
    def test_3_2_10_add_head_to_two_remove_index_3(self):
        """After appending "Structures" followed by appending "Rocks" followed by inserting "Data" at index 0, remove_element_at(3) should raise an IndexError, and the list should be unchanged with a string representation of "[ Data, Structures, Rocks ]" and a length of 3."""
        self.lst.append_element("Structures")
        self.lst.append_element("Rocks")
        self.lst.insert_element_at("Data",0)
        with self.assertRaises(IndexError):
            self.lst.remove_element_at(3)
        self.assertEqual("[ Data, Structures, Rocks ]", str(self.lst))
        self.assertEqual(3, len(self.lst))
    
    def test_3_2_11_add_head_to_two_rotate_left(self):
        """After appending "Structures" followed by appending "Rocks" followed by inserting "Data" at index 0, rotate_left should modify the list so that it has a string representation of "[ Structures, Rocks, Data ]" and a length of 3."""
        self.lst.append_element("Structures")
        self.lst.append_element("Rocks")
        self.lst.insert_element_at("Data",0)
        self.lst.rotate_left()
        self.assertEqual("[ Structures, Rocks, Data ]", str(self.lst))
        self.assertEqual(3, len(self.lst))
    
    def test_3_2_12_add_head_to_two_reversed(self):
        """After appending "Structures" followed by appending "Rocks" followed by inserting "Data" at index 0, reversed(list_object) should return a new list object with a string representation of "[ Rocks, Structures, Data ]" and a length of 3. The original list should be unmodified with a string representation of "[ Data, Structures, Rocks ]" and a length of 3."""
        self.lst.append_element("Structures")
        self.lst.append_element("Rocks")
        self.lst.insert_element_at("Data",0)
        other = reversed(self.lst)
        self.assertEqual("[ Data, Structures, Rocks ]", str(self.lst))
        self.assertEqual(3, len(self.lst))
        self.assertEqual("[ Rocks, Structures, Data ]", str(other))
        self.assertEqual(3, len(other))
    
    def test_3_2_13_add_head_to_two_iterator(self):
        """After appending "Structures" followed by appending "Rocks" followed by inserting "Data" at index 0, a for loop that iterates over the list should cycle three times with the control variable assigned the string "Data" on the first cycle, "Structures" on the second cycle, and "Rocks" on the third cycle. After the loop terminates, the list should be unmodified with a string representation of "[ Data, Structures, Rocks ]" and a length of 3."""
        self.lst.append_element("Structures")
        self.lst.append_element("Rocks")
        self.lst.insert_element_at("Data",0)
        strs = ["Data","Structures","Rocks"]
        count = 0
        for val in self.lst:
            self.assertEqual(strs[count], val)
            count = count + 1
        self.assertEqual(3, count)
        self.assertEqual("[ Data, Structures, Rocks ]", str(self.lst))
        self.assertEqual(3, len(self.lst))
    
    def test_3_3_1_add_middle_to_two_str(self):
        """After appending "Data" followed by appending "Rocks" followed by inserting "Structures" at index 1, the string representation of the list should be "[ Data, Structures, Rocks ]"."""
        self.lst.append_element("Data")
        self.lst.append_element("Rocks")
        self.lst.insert_element_at("Structures",1)
        self.assertEqual('[ Data, Structures, Rocks ]', str(self.lst))
    
    def test_3_3_2_add_middle_to_two_len(self):
        """After appending "Data" followed by appending "Rocks" followed by inserting "Structures" at index 1, the length of the list should be 3."""
        self.lst.append_element("Data")
        self.lst.append_element("Rocks")
        self.lst.insert_element_at("Structures",1)
        self.assertEqual(3, len(self.lst))
    
    def test_3_3_3_add_middle_to_two_get_index_0(self):
        """After appending "Data" followed by appending "Rocks" followed by inserting "Structures" at index 1, get_element_at(0) should return "Data", and the list should be unchanged with a string representation of "[ Data, Structures, Rocks ]" and a length of 3."""
        self.lst.append_element("Data")
        self.lst.append_element("Rocks")
        self.lst.insert_element_at("Structures",1)
        self.assertEqual("Data", self.lst.get_element_at(0))
        self.assertEqual("[ Data, Structures, Rocks ]", str(self.lst))
        self.assertEqual(3, len(self.lst))
    
    def test_3_3_4_add_middle_to_two_get_index_1(self):
        """After appending "Data" followed by appending "Rocks" followed by inserting "Structures" at index 1, get_element_at(1) should return "Structures", and the list should be unchanged with a string representation of "[ Data, Structures, Rocks ]" and a length of 3."""
        self.lst.append_element("Data")
        self.lst.append_element("Rocks")
        self.lst.insert_element_at("Structures",1)
        self.assertEqual("Structures", self.lst.get_element_at(1))
        self.assertEqual("[ Data, Structures, Rocks ]", str(self.lst))
        self.assertEqual(3, len(self.lst))
    
    def test_3_3_5_add_middle_to_two_get_index_2(self):
        """After appending "Data" followed by appending "Rocks" followed by inserting "Structures" at index 1, get_element_at(2) should return "Rocks", and the list should be unchanged with a string representation of "[ Data, Structures, Rocks ]" and a length of 3."""
        self.lst.append_element("Data")
        self.lst.append_element("Rocks")
        self.lst.insert_element_at("Structures",1)
        self.assertEqual("Rocks", self.lst.get_element_at(2))
        self.assertEqual("[ Data, Structures, Rocks ]", str(self.lst))
        self.assertEqual(3, len(self.lst))
    
    def test_3_3_6_add_middle_to_two_get_index_3(self):
        """After appending "Data" followed by appending "Rocks" followed by inserting "Structures" at index 1, get_element_at(3) should raise an IndexError, and the list should be unchanged with a string representation of "[ Data, Structures, Rocks ]" and a length of 3."""
        self.lst.append_element("Data")
        self.lst.append_element("Rocks")
        self.lst.insert_element_at("Structures",1)
        with self.assertRaises(IndexError):
            self.lst.get_element_at(3)
        self.assertEqual("[ Data, Structures, Rocks ]", str(self.lst))
        self.assertEqual(3, len(self.lst))
    
    def test_3_3_7_add_middle_to_two_remove_index_0(self):
        """After appending "Data" followed by appending "Rocks" followed by inserting "Structures" at index 1, remove_element_at(0) should return "Data", and the list should change with a string representation of "[ Structures, Rocks ]" and a length of 2."""
        self.lst.append_element("Data")
        self.lst.append_element("Rocks")
        self.lst.insert_element_at("Structures",1)
        self.assertEqual("Data", self.lst.remove_element_at(0))
        self.assertEqual("[ Structures, Rocks ]", str(self.lst))
        self.assertEqual(2, len(self.lst))
    
    def test_3_3_8_add_middle_to_two_remove_index_1(self):
        """After appending "Data" followed by appending "Rocks" followed by inserting "Structures" at index 1, remove_element_at(1) should return "Structures", and the list should change with a string representation of "[ Data, Rocks ]" and a length of 2."""
        self.lst.append_element("Data")
        self.lst.append_element("Rocks")
        self.lst.insert_element_at("Structures",1)
        self.assertEqual("Structures", self.lst.remove_element_at(1))
        self.assertEqual("[ Data, Rocks ]", str(self.lst))
        self.assertEqual(2, len(self.lst))
    
    def test_3_3_9_add_middle_to_two_remove_index_2(self):
        """After appending "Data" followed by appending "Rocks" followed by inserting "Structures" at index 1, remove_element_at(2) should return "Rocks", and the list should change with a string representation of "[ Data, Structures ]" and a length of 2."""
        self.lst.append_element("Data")
        self.lst.append_element("Rocks")
        self.lst.insert_element_at("Structures",1)
        self.assertEqual("Rocks", self.lst.remove_element_at(2))
        self.assertEqual("[ Data, Structures ]", str(self.lst))
        self.assertEqual(2, len(self.lst))
    
    def test_3_3_10_add_middle_to_two_remove_index_3(self):
        """After appending "Data" followed by appending "Rocks" followed by inserting "Structures" at index 1, remove_element_at(3) should raise an IndexError, and the list should be unchanged with a string representation of "[ Data, Structures, Rocks ]" and a length of 3."""
        self.lst.append_element("Data")
        self.lst.append_element("Rocks")
        self.lst.insert_element_at("Structures",1)
        with self.assertRaises(IndexError):
            self.lst.remove_element_at(3)
        self.assertEqual("[ Data, Structures, Rocks ]", str(self.lst))
        self.assertEqual(3, len(self.lst))
    
    def test_3_3_11_add_middle_to_two_rotate_left(self):
        """After appending "Data" followed by appending "Rocks" followed by inserting "Structures" at index 1, rotate_left should modify the list so that it has a string representation of "[ Structures, Rocks, Data ]" and a length of 3."""
        self.lst.append_element("Data")
        self.lst.append_element("Rocks")
        self.lst.insert_element_at("Structures",1)
        self.lst.rotate_left()
        self.assertEqual("[ Structures, Rocks, Data ]", str(self.lst))
        self.assertEqual(3, len(self.lst))
    
    def test_3_3_12_add_middle_to_two_reversed(self):
        """After appending "Data" followed by appending "Rocks" followed by inserting "Structures" at index 1, reversed(list_object) should return a new list object with a string representation of "[ Rocks, Structures, Data ]" and a length of 3. The original list should be unmodified with a string representation of "[ Data, Structures, Rocks ]" and a length of 3."""
        self.lst.append_element("Data")
        self.lst.append_element("Rocks")
        self.lst.insert_element_at("Structures",1)
        other = reversed(self.lst)
        self.assertEqual("[ Data, Structures, Rocks ]", str(self.lst))
        self.assertEqual(3, len(self.lst))
        self.assertEqual("[ Rocks, Structures, Data ]", str(other))
        self.assertEqual(3, len(other))
    
    def test_3_3_13_add_middle_to_two_iterator(self):
        """After appending "Data" followed by appending "Rocks" followed by inserting "Structures" at index 1, a for loop that iterates over the list should cycle three times with the control variable assigned the string "Data" on the first cycle, "Structures" on the second cycle, and "Rocks" on the third cycle. After the loop terminates, the list should be unmodified with a string representation of "[ Data, Structures, Rocks ]" and a length of 3."""
        self.lst.append_element("Data")
        self.lst.append_element("Rocks")
        self.lst.insert_element_at("Structures",1)
        strs = ["Data","Structures","Rocks"]
        count = 0
        for val in self.lst:
            self.assertEqual(strs[count], val)
            count = count + 1
        self.assertEqual(3, count)
        self.assertEqual("[ Data, Structures, Rocks ]", str(self.lst))
        self.assertEqual(3, len(self.lst))
    
    def test_10_1_empty_negative_index_insert(self):
        """Attempting to insert at index -1 of an empty list should raise an IndexError. The list should be unmodified with a string representation of [ ] and a length of 0."""
        with self.assertRaises(IndexError):
            self.lst.insert_element_at("Data", -1)
        self.assertEqual("[ ]", str(self.lst))
        self.assertEqual(0, len(self.lst))
    
    def test_10_2_empty_negative_index_get(self):
        """Attempting to get at index -1 of an empty list should raise an IndexError. The list should be unmodified with a string representation of [ ] and a length of 0."""
        with self.assertRaises(IndexError):
            self.lst.get_element_at(-1)
        self.assertEqual("[ ]", str(self.lst))
        self.assertEqual(0, len(self.lst))
    
    def test_10_3_empty_negative_index_remove(self):
        """Attempting to remove at index -1 of an empty list should raise an IndexError. The list should be unmodified with a string representation of [ ] and a length of 0."""
        with self.assertRaises(IndexError):
            self.lst.remove_element_at(-1)
        self.assertEqual("[ ]", str(self.lst))
        self.assertEqual(0, len(self.lst))
    
    def test_10_4_one_negative_index_insert(self):
        """Attempting to insert at index -1 of a list with only the string "Data" should raise an IndexError. The list should be unmodified with a string representation of [ Data ] and a length of 1."""
        self.lst.append_element("Data")
        with self.assertRaises(IndexError):
            self.lst.insert_element_at("Structures", -1)
        self.assertEqual("[ Data ]", str(self.lst))
        self.assertEqual(1, len(self.lst))
    
    def test_10_5_one_negative_index_get(self):
        """Attempting to get at index -1 of a list with only the string "Data" should raise an IndexError. The list should be unmodified with a string representation of [ Data ] and a length of 1."""
        self.lst.append_element("Data")
        with self.assertRaises(IndexError):
            self.lst.get_element_at(-1)
        self.assertEqual("[ Data ]", str(self.lst))
        self.assertEqual(1, len(self.lst))
    
    def test_10_6_one_negative_index_remove(self):
        """Attempting to remove at index -1 of a list with only the string "Data" should raise an IndexError. The list should be unmodified with a string representation of [ Data ] and a length of 1."""
        self.lst.append_element("Data")
        with self.assertRaises(IndexError):
            self.lst.remove_element_at(-1)
        self.assertEqual("[ Data ]", str(self.lst))
        self.assertEqual(1, len(self.lst))
    
    def test_11_1_one_None_str(self):
        """Appending None to an empty list should result in a string representation of "[ None ]"."""
        self.lst.append_element(None)
        self.assertEqual('[ None ]', str(self.lst))
    
    def test_11_2_one_None_len(self):
        """Appending None to an empty list should result in a length of 1."""
        self.lst.append_element(None)
        self.assertEqual(1, len(self.lst))
    
    def test_11_3_five_None_str(self):
        """Appending None to an empty list five times should result in a string representation of "[ None, None, None, None, None ]"."""
        for _ in range(5):
            self.lst.append_element(None)
        self.assertEqual('[ None, None, None, None, None ]', str(self.lst))
    
    def test_11_4_five_None_len(self):
        """Appending None to an empty list five times should result in a length of 5."""
        for _ in range(5):
            self.lst.append_element(None)
        self.assertEqual(5, len(self.lst))
    
    def test_11_5_two_end_None_str(self):
        """Appending "Data" followed by appending None should result in a string representation of "[ Data, None ]"."""
        self.lst.append_element('Data')
        self.lst.append_element(None)
        self.assertEqual('[ Data, None ]', str(self.lst))
    
    def test_11_6_two_end_None_len(self):
        """Appending "Data" followed by appending None should result in a length of 2."""
        self.lst.append_element('Data')
        self.lst.append_element(None)
        self.assertEqual(2, len(self.lst))
    
    def test_11_7_three_insert_None_head_str(self):
        """Appending "Data" followed by appending "Structures" followed by inserting None at index 0 should result in a string representation of "[ None, Data, Structures ]"."""
        self.lst.append_element('Data')
        self.lst.append_element('Structures')
        self.lst.insert_element_at(None,0)
        self.assertEqual('[ None, Data, Structures ]', str(self.lst))
    
    def test_11_8_three_insert_None_head_len(self):
        """Appending "Data" followed by appending "Structures" followed by inserting None at index 0 should result inlength of 3."""
        self.lst.append_element('Data')
        self.lst.append_element('Structures')
        self.lst.insert_element_at(None,0)
        self.assertEqual(3, len(self.lst))
    
    def test_11_9_three_insert_None_middle_str(self):
        """Appending "Data" followed by appending "Structures" followed by inserting None at index 1 should result in a string representation of "[ Data, None, Structures ]"."""
        self.lst.append_element('Data')
        self.lst.append_element('Structures')
        self.lst.insert_element_at(None,1)
        self.assertEqual('[ Data, None, Structures ]', str(self.lst))
    
    def test_11_10_three_insert_None_middle_len(self):
        """Appending "Data" followed by appending "Structures" followed by inserting None at index 1 should result in a length of 3."""
        self.lst.append_element('Data')
        self.lst.append_element('Structures')
        self.lst.insert_element_at(None,1)
        self.assertEqual(3, len(self.lst))
    
    def test_11_11_three_append_None_str(self):
        """Appending "Data" followed by appending "Structures" followed by appending None  should result in a string representation of "[ Data, Structures, None ]"."""
        self.lst.append_element('Data')
        self.lst.append_element('Structures')
        self.lst.append_element(None)
        self.assertEqual('[ Data, Structures, None ]', str(self.lst))
    
    def test_11_12_three_append_None_middle_len(self):
        """Appending "Data" followed by appending "Structures" followed by appending None  should result in a length of 3."""
        self.lst.append_element('Data')
        self.lst.append_element('Structures')
        self.lst.append_element(None)
        self.assertEqual(3, len(self.lst))
    
if __name__ == '__main__':
  unittest.main(module='Linked_List_Test')
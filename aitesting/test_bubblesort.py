import unittest
from aitesting.bubblesort import bubble_sort

class TestBubbleSort(unittest.TestCase):
    def test_sorts_empty_list_and_returns_new_list(self):
        data = []
        result = bubble_sort(data)
        self.assertEqual(result, [])
        self.assertIsNot(result, data)

    def test_sorts_single_element_list(self):
        data = [1]
        result = bubble_sort(data)
        self.assertEqual(result, [1])

    def test_sorts_in_ascending_order_by_default(self):
        data = [3, 1, 4, 1, 5, 9, 2]
        result = bubble_sort(data)
        self.assertEqual(result, sorted(data))

    def test_sorts_in_descending_order_when_requested(self):
        data = [3, 1, 4, 1, 5, 9, 2]
        result = bubble_sort(data, ascending=False)
        self.assertEqual(result, sorted(data, reverse=True))

    def test_does_not_modify_original_iterable(self):
        data = [3, 2, 1]
        copy = list(data)
        _ = bubble_sort(data)
        self.assertEqual(data, copy)

    def test_raises_type_error_for_uncomparable_items(self):
        data = [1, 'two', 3]
        with self.assertRaises(TypeError):
            bubble_sort(data)

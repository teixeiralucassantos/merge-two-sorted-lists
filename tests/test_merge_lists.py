import random

from merge_two_sorted_lists import merge_two_sorted_lists, to_linked_list, to_list


class TestMergeTwoSortedLists:
    def test_a_classic_example(self):
        result = merge_two_sorted_lists(to_linked_list([1, 2, 4]), to_linked_list([1, 3, 4]))
        assert to_list(result) == [1, 1, 2, 3, 4, 4]

    def test_both_lists_empty(self):
        assert to_list(merge_two_sorted_lists(to_linked_list([]), to_linked_list([]))) == []

    def test_one_list_empty(self):
        assert to_list(merge_two_sorted_lists(to_linked_list([]), to_linked_list([0]))) == [0]
        assert to_list(merge_two_sorted_lists(to_linked_list([0]), to_linked_list([]))) == [0]

    def test_one_list_entirely_smaller_than_the_other(self):
        result = merge_two_sorted_lists(to_linked_list([1, 2, 3]), to_linked_list([4, 5, 6]))
        assert to_list(result) == [1, 2, 3, 4, 5, 6]

    def test_ties_take_from_list_a_first(self):
        """Verifies the merge is stable with respect to which
        list a tied value came from, by checking that the node
        objects themselves (not just values) are ordered with
        list_a's node first."""
        node_a = to_linked_list([5])
        node_b = to_linked_list([5])
        result = merge_two_sorted_lists(node_a, node_b)
        assert result is node_a
        assert result.next is node_b


class TestRandomStressAgainstPythonsSorted:
    def test_many_random_list_pairs_match_pythons_own_sorted(self):
        """The core correctness property: merging two sorted
        linked lists must produce exactly the same sequence as
        Python's own `sorted(a + b)` on the combined values -
        confirming the single forward pass correctly interleaves
        both lists, across many random list lengths and values."""
        rng = random.Random(1)
        for _ in range(200):
            list_a = sorted(rng.randint(0, 50) for _ in range(rng.randint(0, 10)))
            list_b = sorted(rng.randint(0, 50) for _ in range(rng.randint(0, 10)))
            result = merge_two_sorted_lists(to_linked_list(list_a), to_linked_list(list_b))
            assert to_list(result) == sorted(list_a + list_b)

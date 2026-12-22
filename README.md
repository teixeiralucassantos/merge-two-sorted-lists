# merge-two-sorted-lists

Merging two already-sorted singly linked lists into a single
sorted linked list, built entirely from scratch by splicing
existing nodes together rather than copying values into new ones.

## Decisions worth knowing

- **A dummy head node avoids special-casing the very first node of
  the result** - a simplification used throughout this project
  family whenever a linked list is built up incrementally.
- **At each step, whichever list's current front has the smaller
  value is appended and advanced**; ties are broken by taking from
  `list_a` first, making the merge stable with respect to which
  input list a tied value originated from -
  `test_ties_take_from_list_a_first` verifies this directly by
  checking node identity, not just values.
- **Once either list is exhausted, the other list's entire
  remaining tail is attached in one step**, with no further
  element-by-element comparison - it is already internally sorted,
  and every one of its values is, by the problem's own sorted-
  input assumption, at least as large as everything already placed
  in the result.
- **Existing nodes are relinked, not copied** - the function
  reuses the two input lists' own `ListNode` objects, which is why
  the result shares structure with (and mutates the `next`
  pointers of) its two inputs.

## Usage

```python
from merge_two_sorted_lists import merge_two_sorted_lists, to_linked_list, to_list

result = merge_two_sorted_lists(to_linked_list([1, 2, 4]), to_linked_list([1, 3, 4]))
to_list(result)  # [1, 1, 2, 3, 4, 4]
```

## Tests

`pytest` (6 tests) plus an end-to-end demo: a two-leaderboard-
merging scenario, empty-list and one-entirely-smaller cases, a
tie-stability check verifying node identity, and 200 random list
pairs matched against Python's own `sorted(a + b)`.

- `test_many_random_list_pairs_match_pythons_own_sorted` is the
  strongest available correctness check - confirming the single
  forward pass correctly interleaves both lists, across many
  random list lengths and values.

## Known limitations

- Assumes both inputs are already sorted in non-decreasing order;
  passing an unsorted list produces an unspecified (not
  necessarily sorted) result, since the merge relies entirely on
  that assumption rather than verifying it.
- Mutates the input lists' node `next` pointers in place (by
  relinking them into the result); a caller needing to preserve
  the original two lists separately must build fresh copies first.

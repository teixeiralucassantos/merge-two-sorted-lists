"""Merging two already-sorted singly linked lists into a single
sorted linked list, built from scratch, by splicing existing nodes
together (not copying values into new nodes) - a dummy head node
and a single forward pass comparing the two lists' current fronts
is all this needs."""

from __future__ import annotations

from dataclasses import dataclass

__all__ = ["ListNode", "merge_two_sorted_lists", "to_linked_list", "to_list"]


@dataclass
class ListNode:
    value: int
    next: "ListNode | None" = None


def to_linked_list(values: list[int]) -> ListNode | None:
    head: ListNode | None = None
    for value in reversed(values):
        head = ListNode(value, head)
    return head


def to_list(head: ListNode | None) -> list[int]:
    values = []
    node = head
    while node is not None:
        values.append(node.value)
        node = node.next
    return values


def merge_two_sorted_lists(list_a: ListNode | None, list_b: ListNode | None) -> ListNode | None:
    """Returns the head of a single sorted linked list formed by
    merging `list_a` and `list_b`, both assumed already sorted in
    non-decreasing order, by splicing the existing nodes together
    rather than allocating new ones.

    A dummy head node avoids special-casing the very first node
    of the result. At each step, whichever of the two lists'
    current front nodes has the smaller value is appended next and
    advanced - ties are broken by taking from `list_a` first,
    which keeps the merge stable (if two equal values originated
    from the two different lists, `list_a`'s copy comes first in
    the result). Once either list is exhausted, the other list's
    *entire remaining tail* is simply attached in one step - it is
    already sorted internally, and every one of its values is, by
    the problem's own sorted-input assumption, at least as large as
    everything already placed in the result, so no further
    element-by-element comparison is needed.
    """
    dummy = ListNode(0)
    tail = dummy

    while list_a is not None and list_b is not None:
        if list_a.value <= list_b.value:
            tail.next = list_a
            list_a = list_a.next
        else:
            tail.next = list_b
            list_b = list_b.next
        tail = tail.next

    tail.next = list_a if list_a is not None else list_b

    return dummy.next

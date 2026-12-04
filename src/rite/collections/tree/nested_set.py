# =============================================================================
# Docstring
# =============================================================================

"""
Nested Set Structure Module
===========================

This module provides a `NestedSetStructure` class that allows for the
management of hierarchical relationships between items. It supports
adding items with parent-child relationships, retrieving children and parents,
and provides a way to retrieve all items in a nested, flattened order.

"""

# =============================================================================
# Imports
# =============================================================================

# Import | Future
from __future__ import annotations

# Import | Standard Library
from collections.abc import Iterator
from typing import Any

# =============================================================================
# Classes
# =============================================================================


class NestedSetStructure:
    """
    Nested Set Structure Class
    ==========================

    A structure to track items and their hierarchical relationships.
    Supports multi-level trees with parent/child tracking. Useful for
    scenarios like recursive publishing, dependency resolution, or
    graph-like traversal.

    Items must be hashable; membership uses equality (``==`` and hash),
    and :meth:`original` returns the instance stored first.

    Example:
        >>> nested = NestedSetStructure()
        >>> nested.add("page")
        >>> nested.add("block", parent="page")
        >>> nested.add("other")
        >>> nested.nested_items()
        ['page', 'block', 'other']
        >>> nested.nested_items(nested=True)
        ['page', ['block'], 'other']

    """

    def __init__(self) -> None:
        """Initialize the nested set structure."""
        self._root_elements: list[Any] = []
        # Every known item, mapped to itself (the first stored instance).
        self._items: dict[Any, Any] = {}
        self._children: dict[Any, list[Any]] = {}
        self._parent: dict[Any, Any] = {}

    def __contains__(self, item: Any) -> bool:
        """Check if an item is in the structure."""
        return item in self._items

    def __len__(self) -> int:
        """Return the number of items (roots and children)."""
        return len(self._items)

    def __iter__(self) -> Iterator[Any]:
        """Return an iterator over all items in insertion order."""
        return iter(list(self._items))

    def add(
        self,
        item: Any,
        parent: Any | None = None,
    ) -> None:
        """
        Add an item to the structure, optionally specifying a parent.

        An item that is already present is left where it is. A parent
        that is not present yet is added as a root first, so the item
        always shows up in :meth:`nested_items`.
        """
        if item in self._items:
            return

        if parent is None:
            self._root_elements.append(item)
        else:
            if parent not in self._items:
                self.add(parent)
            self._children[parent].append(item)
            self._parent[item] = parent

        self._items[item] = item
        self._children[item] = []

    def children(self, item: Any) -> list[Any]:
        """
        Return a copy of the children of the given item.
        If the item has no children, returns an empty list.
        """
        return list(self._children.get(item, []))

    def parent(self, item: Any) -> Any | None:
        """Return the parent of the given item, or None if it has no parent."""
        return self._parent.get(item)

    def original(self, item: Any) -> Any:
        """
        Return the original object stored in the set that equals `item`,
        or `item` itself if not found. This is useful for matching
        back to canonical instances.
        """
        return self._items.get(item, item)

    def nested_items(self, nested: bool = False) -> list[Any]:
        """
        Return all items in hierarchy order (each item before its children).

        Args:
            nested: False (default) returns one flat list. True returns
                each item followed by a list of its descendants in the
                same shape (``['page', ['block'], 'other']``), the input
                Django's ``unordered_list`` filter expects.

        Returns:
            list[Any]: The items.
        """
        items: list[Any] = []
        self._add_nested_items(self._root_elements, items, nested)
        return items

    def _add_nested_items(
        self,
        items: list[Any],
        result: list[Any],
        nested: bool,
    ) -> None:
        """Recursively add items and their children to ``result``."""
        for item in items:
            result.append(item)
            children = self._children[item]
            if not children:
                continue
            if nested:
                sub: list[Any] = []
                self._add_nested_items(children, sub, nested)
                result.append(sub)
            else:
                self._add_nested_items(children, result, nested)


# =============================================================================
# Module Exports
# =============================================================================

__all__: list[str] = [
    "NestedSetStructure",
]

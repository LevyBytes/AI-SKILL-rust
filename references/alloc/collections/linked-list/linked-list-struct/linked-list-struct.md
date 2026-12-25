# `std::collections::LinkedList` struct and its module

## `std::collections::linked_list::LinkedList` struct

```rust
pub struct LinkedList<T, A: Allocator = Global> { /* private fields */ }
```

`std::collections::linked_list::LinkedList`, also `std::collections::LinkedList`, `alloc::collections::linked_list::LinkedList`, `alloc::collections::LinkedList`.

Stable since 1.0.0.

A doubly-linked list with owned nodes.

The `LinkedList` allows pushing and popping elements at either end
in constant time.

A `LinkedList` with a known list of items can be initialized from an array:

```rust
use std::collections::LinkedList;

let list = LinkedList::from([1, 2, 3]);
```

NOTE: It is almost always better to use [`Vec`](../../../vec/vec-struct/vec-struct.md) or [`VecDeque`](../../vec-deque/vec-deque-struct/vec-deque-struct.md) because
array-based containers are generally faster,
more memory efficient, and make better use of CPU cache.

## `std::collections::linked_list` module

Module `std::collections::linked_list`, also `alloc::collections::linked_list`. Stable since 1.0.0.

A doubly-linked list with owned nodes.

The `LinkedList` allows pushing and popping elements at either end
in constant time.

NOTE: It is almost always better to use [`Vec`](../../../vec/vec-struct/vec-struct.md) or [`VecDeque`](../../vec-deque/vec-deque-struct/vec-deque-struct.md) because
array-based containers are generally faster,
more memory efficient, and make better use of CPU cache.

Source: [`linked_list.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/linked_list.rs#L51).

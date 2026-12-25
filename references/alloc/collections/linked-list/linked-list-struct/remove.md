# `LinkedList`: `remove`

```rust
pub fn remove(&mut self, at: usize) -> T
```

`impl<T, A: Allocator> LinkedList<T, A>`. Nightly-only: `linked_list_remove`.

Removes the element at the given index and returns it.

This operation should compute in *O*(*n*) time.

## Panics

Panics if at >= len

## Examples

```rust
#![feature(linked_list_remove)]
use std::collections::LinkedList;

let mut d = LinkedList::new();

d.push_front(1);
d.push_front(2);
d.push_front(3);

assert_eq!(d.remove(1), 2);
assert_eq!(d.remove(0), 3);
assert_eq!(d.remove(0), 1);
```

Source: [`linked_list.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/linked_list.rs#L1070).

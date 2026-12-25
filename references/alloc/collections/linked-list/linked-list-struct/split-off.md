# `LinkedList`: `split_off`

```rust
pub fn split_off(&mut self, at: usize) -> LinkedList<T, A>
where
    A: AllocatorClone,
```

`impl<T, A: Allocator> LinkedList<T, A>`. Stable since 1.0.0.

Splits the list into two at the given index. Returns everything after the given index,
including the index.

This operation should compute in *O*(*n*) time.

## Panics

Panics if `at > len`.

## Examples

```rust
use std::collections::LinkedList;

let mut d = LinkedList::new();

d.push_front(1);
d.push_front(2);
d.push_front(3);

let mut split = d.split_off(2);

assert_eq!(split.pop_front(), Some(1));
assert_eq!(split.pop_front(), None);
```

Source: [`linked_list.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/linked_list.rs#L1010).

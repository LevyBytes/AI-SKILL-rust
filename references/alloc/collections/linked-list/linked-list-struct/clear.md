# `LinkedList`: `clear`

```rust
pub fn clear(&mut self)
```

`impl<T, A: Allocator> LinkedList<T, A>`. Stable since 1.0.0.

Removes all elements from the `LinkedList`.

This operation should compute in *O*(*n*) time.

## Examples

```rust
use std::collections::LinkedList;

let mut dl = LinkedList::new();

dl.push_front(2);
dl.push_front(1);
assert_eq!(dl.len(), 2);
assert_eq!(dl.front(), Some(&1));

dl.clear();
assert_eq!(dl.len(), 0);
assert_eq!(dl.front(), None);
```

Source: [`linked_list.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/linked_list.rs#L696).

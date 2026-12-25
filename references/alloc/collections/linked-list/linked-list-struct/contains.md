# `LinkedList`: `contains`

```rust
pub fn contains(&self, x: &T) -> bool
where
    T: PartialEq<T>,
```

`impl<T, A: Allocator> LinkedList<T, A>`. Stable since 1.12.0.

Returns `true` if the `LinkedList` contains an element equal to the
given value.

This operation should compute linearly in *O*(*n*) time.

## Examples

```rust
use std::collections::LinkedList;

let mut list: LinkedList<u32> = LinkedList::new();

list.push_back(0);
list.push_back(1);
list.push_back(2);

assert_eq!(list.contains(&0), true);
assert_eq!(list.contains(&10), false);
```

Source: [`linked_list.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/linked_list.rs#L728).

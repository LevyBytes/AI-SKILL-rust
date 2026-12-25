# `LinkedList`: counting elements with `len` and `is_empty`

## `is_empty`

```rust
#[must_use]
pub fn is_empty(&self) -> bool
```

`impl<T, A: Allocator> LinkedList<T, A>`. Stable since 1.0.0.

Returns `true` if the `LinkedList` is empty.

This operation should compute in *O*(1) time.

### Examples

```rust
use std::collections::LinkedList;

let mut dl = LinkedList::new();
assert!(dl.is_empty());

dl.push_front("foo");
assert!(!dl.is_empty());
```

## `len`

```rust
#[must_use]
pub fn len(&self) -> usize
```

`impl<T, A: Allocator> LinkedList<T, A>`. Stable since 1.0.0.

Returns the length of the `LinkedList`.

This operation should compute in *O*(1) time.

### Examples

```rust
use std::collections::LinkedList;

let mut dl = LinkedList::new();

dl.push_front(2);
assert_eq!(dl.len(), 1);

dl.push_front(1);
assert_eq!(dl.len(), 2);

dl.push_back(3);
assert_eq!(dl.len(), 3);
```

Source: [`linked_list.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/linked_list.rs#L642).

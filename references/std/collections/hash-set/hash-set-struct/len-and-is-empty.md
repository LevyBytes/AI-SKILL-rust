# `HashSet`: `len` and `is_empty`

## `len`

```rust
pub fn len(&self) -> usize
```

`impl<T, S, A: Allocator> HashSet<T, S, A>`. Stable since 1.0.0.

Returns the number of elements in the set.

### Examples

```rust
use std::collections::HashSet;

let mut v = HashSet::new();
assert_eq!(v.len(), 0);
v.insert(1);
assert_eq!(v.len(), 1);
```

## `is_empty`

```rust
pub fn is_empty(&self) -> bool
```

`impl<T, S, A: Allocator> HashSet<T, S, A>`. Stable since 1.0.0.

Returns `true` if the set contains no elements.

### Examples

```rust
use std::collections::HashSet;

let mut v = HashSet::new();
assert!(v.is_empty());
v.insert(1);
assert!(!v.is_empty());
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/set.rs#L406).

# `BTreeSet`: removing the smallest and largest elements with `pop_first` and `pop_last`

## `pop_first`

```rust
pub fn pop_first(&mut self) -> Option<T>
where
    T: Ord,
```

`impl<T, A: AllocatorClone> BTreeSet<T, A>`. Stable since 1.66.0.

Removes the first element from the set and returns it, if any.
The first element is always the minimum element in the set.

### Examples

```rust
use std::collections::BTreeSet;

let mut set = BTreeSet::new();

set.insert(1);
while let Some(n) = set.pop_first() {
    assert_eq!(n, 1);
}
assert!(set.is_empty());
```

## `pop_last`

```rust
pub fn pop_last(&mut self) -> Option<T>
where
    T: Ord,
```

`impl<T, A: AllocatorClone> BTreeSet<T, A>`. Stable since 1.66.0.

Removes the last element from the set and returns it, if any.
The last element is always the maximum element in the set.

### Examples

```rust
use std::collections::BTreeSet;

let mut set = BTreeSet::new();

set.insert(1);
while let Some(n) = set.pop_last() {
    assert_eq!(n, 1);
}
assert!(set.is_empty());
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set.rs#L842).

# `BTreeSet`: the smallest and largest elements with `first` and `last`

## `first`

```rust
#[must_use]
pub fn first(&self) -> Option<&T>
where
    T: Ord,
```

`impl<T, A: AllocatorClone> BTreeSet<T, A>`. Stable since 1.66.0.

Returns a reference to the first element in the set, if any.
This element is always the minimum of all elements in the set.

### Examples

Basic usage:

```rust
use std::collections::BTreeSet;

let mut set = BTreeSet::new();
assert_eq!(set.first(), None);
set.insert(1);
assert_eq!(set.first(), Some(&1));
set.insert(2);
assert_eq!(set.first(), Some(&1));
```

## `last`

```rust
#[must_use]
pub fn last(&self) -> Option<&T>
where
    T: Ord,
```

`impl<T, A: AllocatorClone> BTreeSet<T, A>`. Stable since 1.66.0.

Returns a reference to the last element in the set, if any.
This element is always the maximum of all elements in the set.

### Examples

Basic usage:

```rust
use std::collections::BTreeSet;

let mut set = BTreeSet::new();
assert_eq!(set.last(), None);
set.insert(1);
assert_eq!(set.last(), Some(&1));
set.insert(2);
assert_eq!(set.last(), Some(&2));
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set.rs#L791).

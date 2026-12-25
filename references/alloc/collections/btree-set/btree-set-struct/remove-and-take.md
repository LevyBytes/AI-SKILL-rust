# `BTreeSet`: deleting an element with `remove` and `take`

## `remove`

```rust
pub fn remove<Q>(&mut self, value: &Q) -> bool
where
    T: Borrow<Q> + Ord,
    Q: Ord + ?Sized,
```

`impl<T, A: AllocatorClone> BTreeSet<T, A>`. Stable since 1.0.0.

If the set contains an element equal to the value, removes it from the
set and drops it. Returns whether such an element was present.

[Lookup by a borrowed form of the value, whose ordering must match](get.md).

### Examples

```rust
use std::collections::BTreeSet;

let mut set = BTreeSet::new();

set.insert(2);
assert_eq!(set.remove(&2), true);
assert_eq!(set.remove(&2), false);
```

## `take`

```rust
pub fn take<Q>(&mut self, value: &Q) -> Option<T>
where
    T: Borrow<Q> + Ord,
    Q: Ord + ?Sized,
```

`impl<T, A: AllocatorClone> BTreeSet<T, A>`. Stable since 1.9.0.

Removes and returns the element in the set, if any, that is equal to
the value.

[Lookup by a borrowed form of the value, whose ordering must match](get.md).

### Examples

```rust
use std::collections::BTreeSet;

let mut set = BTreeSet::from([1, 2, 3]);
assert_eq!(set.take(&2), Some(2));
assert_eq!(set.take(&2), None);
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set.rs#L1052).

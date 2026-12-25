# `BTreeSet`: comparing sets with `is_subset`, `is_superset` and `is_disjoint`

## `is_disjoint`

```rust
#[must_use]
pub fn is_disjoint(&self, other: &BTreeSet<T, A>) -> bool
where
    T: Ord,
```

`impl<T, A: AllocatorClone> BTreeSet<T, A>`. Stable since 1.0.0.

Returns `true` if `self` has no elements in common with `other`.
This is equivalent to checking for an empty intersection.

### Examples

```rust
use std::collections::BTreeSet;

let a = BTreeSet::from([1, 2, 3]);
let mut b = BTreeSet::new();

assert_eq!(a.is_disjoint(&b), true);
b.insert(4);
assert_eq!(a.is_disjoint(&b), true);
b.insert(1);
assert_eq!(a.is_disjoint(&b), false);
```

## `is_subset`

```rust
#[must_use]
pub fn is_subset(&self, other: &BTreeSet<T, A>) -> bool
where
    T: Ord,
```

`impl<T, A: AllocatorClone> BTreeSet<T, A>`. Stable since 1.0.0.

Returns `true` if the set is a subset of another,
i.e., `other` contains at least all the elements in `self`.

### Examples

```rust
use std::collections::BTreeSet;

let sup = BTreeSet::from([1, 2, 3]);
let mut set = BTreeSet::new();

assert_eq!(set.is_subset(&sup), true);
set.insert(2);
assert_eq!(set.is_subset(&sup), true);
set.insert(4);
assert_eq!(set.is_subset(&sup), false);
```

## `is_superset`

```rust
#[must_use]
pub fn is_superset(&self, other: &BTreeSet<T, A>) -> bool
where
    T: Ord,
```

`impl<T, A: AllocatorClone> BTreeSet<T, A>`. Stable since 1.0.0.

Returns `true` if the set is a superset of another,
i.e., `self` contains at least all the elements in `other`.

### Examples

```rust
use std::collections::BTreeSet;

let sub = BTreeSet::from([1, 2]);
let mut set = BTreeSet::new();

assert_eq!(set.is_superset(&sub), false);

set.insert(0);
set.insert(1);
assert_eq!(set.is_superset(&sub), false);

set.insert(2);
assert_eq!(set.is_superset(&sub), true);
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set.rs#L657).

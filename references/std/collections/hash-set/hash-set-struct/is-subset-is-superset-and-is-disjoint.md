# `HashSet`: `is_subset`, `is_superset` and `is_disjoint`

## `is_disjoint`

```rust
pub fn is_disjoint(&self, other: &HashSet<T, S, A>) -> bool
```

`impl<T, S, A> HashSet<T, S, A> where T: Eq + Hash, S: BuildHasher, A: Allocator`. Stable since 1.0.0.

Returns `true` if `self` has no elements in common with `other`.
This is equivalent to checking for an empty intersection.

### Examples

```rust
use std::collections::HashSet;

let a = HashSet::from([1, 2, 3]);
let mut b = HashSet::new();

assert_eq!(a.is_disjoint(&b), true);
b.insert(4);
assert_eq!(a.is_disjoint(&b), true);
b.insert(1);
assert_eq!(a.is_disjoint(&b), false);
```

## `is_subset`

```rust
pub fn is_subset(&self, other: &HashSet<T, S, A>) -> bool
```

`impl<T, S, A> HashSet<T, S, A> where T: Eq + Hash, S: BuildHasher, A: Allocator`. Stable since 1.0.0.

Returns `true` if the set is a subset of another,
i.e., `other` contains at least all the values in `self`.

### Examples

```rust
use std::collections::HashSet;

let sup = HashSet::from([1, 2, 3]);
let mut set = HashSet::new();

assert_eq!(set.is_subset(&sup), true);
set.insert(2);
assert_eq!(set.is_subset(&sup), true);
set.insert(4);
assert_eq!(set.is_subset(&sup), false);
```

## `is_superset`

```rust
pub fn is_superset(&self, other: &HashSet<T, S, A>) -> bool
```

`impl<T, S, A> HashSet<T, S, A> where T: Eq + Hash, S: BuildHasher, A: Allocator`. Stable since 1.0.0.

Returns `true` if the set is a superset of another,
i.e., `self` contains at least all the values in `other`.

### Examples

```rust
use std::collections::HashSet;

let sub = HashSet::from([1, 2]);
let mut set = HashSet::new();

assert_eq!(set.is_superset(&sub), false);

set.insert(0);
set.insert(1);
assert_eq!(set.is_superset(&sub), false);

set.insert(2);
assert_eq!(set.is_superset(&sub), true);
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/set.rs#L955).

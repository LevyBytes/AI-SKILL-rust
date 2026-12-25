# `std::ops::Bound` enum

`std::ops::Bound`, also `core::ops::Bound`.

```rust
pub enum Bound<T> {
    Included(T),
    Excluded(T),
    Unbounded,
}
```

Stable since 1.17.0.

An endpoint of a range of keys.

## Examples

`Bound`s are range endpoints:

```rust
use std::ops::Bound::*;
use std::ops::RangeBounds;

assert_eq!((..100).start_bound(), Unbounded);
assert_eq!((1..12).start_bound(), Included(&1));
assert_eq!((1..12).end_bound(), Excluded(&12));
```

Using a tuple of `Bound`s as an argument to [`BTreeMap::range`](../../../../alloc/collections/btree-map/btree-map-struct/range-and-range-mut.md#range).
Note that in most cases, it's better to use range syntax (`1..5`) instead.

```rust
use std::collections::BTreeMap;
use std::ops::Bound::{Excluded, Included, Unbounded};

let mut map = BTreeMap::new();
map.insert(3, "a");
map.insert(5, "b");
map.insert(8, "c");

for (key, value) in map.range((Excluded(3), Included(8))) {
    println!("{key}: {value}");
}

assert_eq!(Some((&3, &"a")), map.range((Unbounded, Included(5))).next());
```

## Variants

- **`Included`**: An inclusive bound.
- **`Excluded`**: An exclusive bound.
- **`Unbounded`**: An infinite endpoint. Indicates that there is no bound in this direction.

## Trait implementations

```rust
impl<T: Clone> Clone for Bound<T>
impl<T: Eq> Eq for Bound<T>
impl<T: PartialEq> StructuralPartialEq for Bound<T>
impl<T: PartialEq> PartialEq for Bound<T>
impl<T: Copy> Copy for Bound<T>
impl<T: Debug> Debug for Bound<T>
impl<T: Hash> Hash for Bound<T>
```

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/range.rs#L710).

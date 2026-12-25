# `std::collections::btree_set::Range` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct Range<'a, T: 'a> { /* private fields */ }
```

`std::collections::btree_set::Range`, also `alloc::collections::btree_set::Range`. Stable since 1.17.0.

An iterator over a sub-range of items in a `BTreeSet`.

This `struct` is created by the [`range`](../btree-set-struct/range.md) method on [`BTreeSet`](../btree-set-struct/btree-set-struct.md).
See its documentation for more.

## `Default` for `Range<'_, T>`

```rust
impl<T> Default for Range<'_, T> {
    fn default() -> Self;
}
```

Stable since 1.70.0.

Creates an empty `btree_set::Range`.

```rust
# use std::collections::btree_set;
let iter: btree_set::Range<'_, u8> = Default::default();
assert_eq!(iter.count(), 0);
```

## Trait implementations

```rust
impl<'a, T: Debug + 'a> Debug for Range<'a, T>
impl<T> Clone for Range<'_, T>
impl<'a, T> Iterator for Range<'a, T>
impl<'a, T> DoubleEndedIterator for Range<'a, T>
impl<T> FusedIterator for Range<'_, T>
impl<T> Default for Range<'_, T>
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set.rs#L170).

# `std::collections::btree_set::Iter` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct Iter<'a, T: 'a> { /* private fields */ }
```

`std::collections::btree_set::Iter`, also `alloc::collections::btree_set::Iter`. Stable since 1.0.0.

An iterator over the items of a `BTreeSet`.

This `struct` is created by the [`iter`](../btree-set-struct/iter-and-into-iterator.md#iter) method on [`BTreeSet`](../btree-set-struct/btree-set-struct.md).
See its documentation for more.

## `Default` for `Iter<'_, T>`

```rust
impl<T> Default for Iter<'_, T> {
    fn default() -> Self;
}
```

Stable since 1.70.0.

Creates an empty `btree_set::Iter`.

```rust
# use std::collections::btree_set;
let iter: btree_set::Iter<'_, u8> = Default::default();
assert_eq!(iter.len(), 0);
```

## Trait implementations

```rust
impl<T: Debug> Debug for Iter<'_, T>
impl<T> Clone for Iter<'_, T>
impl<'a, T> Iterator for Iter<'a, T>
impl<'a, T> DoubleEndedIterator for Iter<'a, T>
impl<T> ExactSizeIterator for Iter<'_, T>
impl<T> TrustedLen for Iter<'_, T>
impl<T> FusedIterator for Iter<'_, T>
impl<T> Default for Iter<'_, T>
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set.rs#L135).

# `std::collections::btree_map::IntoValues` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct IntoValues<K, V, A: AllocatorClone = Global> { /* private fields */ }
```

`std::collections::btree_map::IntoValues`, also `alloc::collections::btree_map::IntoValues`. Stable since 1.54.0.

An owning iterator over the values of a `BTreeMap`.

This `struct` is created by the [`into_values`](../btree-map-struct/values-values-mut-and-into-values.md#into_values) method on [`BTreeMap`](../btree-map-struct/btree-map-struct.md).
See its documentation for more.

## `Default` for `IntoValues<K, V, A>`

```rust
impl<K, V, A> Default for IntoValues<K, V, A> where A: AllocatorClone + Default {
    fn default() -> Self;
}
```

Stable since 1.70.0.

Creates an empty `btree_map::IntoValues`.

```rust
# use std::collections::btree_map;
let iter: btree_map::IntoValues<u8, u8> = Default::default();
assert_eq!(iter.len(), 0);
```

## Trait implementations

```rust
impl<K, V: Debug, A: AllocatorClone> Debug for IntoValues<K, V, A>
impl<K, V, A: AllocatorClone> Iterator for IntoValues<K, V, A>
impl<K, V, A: AllocatorClone> DoubleEndedIterator for IntoValues<K, V, A>
impl<K, V, A: AllocatorClone> ExactSizeIterator for IntoValues<K, V, A>
impl<K, V, A: AllocatorClone> TrustedLen for IntoValues<K, V, A>
impl<K, V, A: AllocatorClone> FusedIterator for IntoValues<K, V, A>
impl<K, V, A> Default for IntoValues<K, V, A> where A: AllocatorClone + Default
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L577).

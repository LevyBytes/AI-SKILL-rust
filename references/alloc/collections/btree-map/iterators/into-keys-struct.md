# `std::collections::btree_map::IntoKeys` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct IntoKeys<K, V, A: AllocatorClone = Global> { /* private fields */ }
```

`std::collections::btree_map::IntoKeys`, also `alloc::collections::btree_map::IntoKeys`. Stable since 1.54.0.

An owning iterator over the keys of a `BTreeMap`.

This `struct` is created by the [`into_keys`](../btree-map-struct/keys-and-into-keys.md#into_keys) method on [`BTreeMap`](../btree-map-struct/btree-map-struct.md).
See its documentation for more.

## `Default` for `IntoKeys<K, V, A>`

```rust
impl<K, V, A> Default for IntoKeys<K, V, A> where A: AllocatorClone + Default {
    fn default() -> Self;
}
```

Stable since 1.70.0.

Creates an empty `btree_map::IntoKeys`.

```rust
# use std::collections::btree_map;
let iter: btree_map::IntoKeys<u8, u8> = Default::default();
assert_eq!(iter.len(), 0);
```

## Trait implementations

```rust
impl<K: Debug, V, A: AllocatorClone> Debug for IntoKeys<K, V, A>
impl<K, V, A: AllocatorClone> Iterator for IntoKeys<K, V, A>
impl<K, V, A: AllocatorClone> DoubleEndedIterator for IntoKeys<K, V, A>
impl<K, V, A: AllocatorClone> ExactSizeIterator for IntoKeys<K, V, A>
impl<K, V, A: AllocatorClone> TrustedLen for IntoKeys<K, V, A>
impl<K, V, A: AllocatorClone> FusedIterator for IntoKeys<K, V, A>
impl<K, V, A> Default for IntoKeys<K, V, A> where A: AllocatorClone + Default
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L554).

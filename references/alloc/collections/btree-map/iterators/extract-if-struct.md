# `std::collections::btree_map::ExtractIf` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed; use `retain` or `extract_if().for_each(drop)` to remove and discard elements"]
pub struct ExtractIf<'a, K, V, R, F, A: AllocatorClone = Global> { /* private fields */ }
```

`std::collections::btree_map::ExtractIf`, also `alloc::collections::btree_map::ExtractIf`. Stable since 1.91.0.

This `struct` is created by the [`extract_if`](../btree-map-struct/extract-if.md) method on [`BTreeMap`](../btree-map-struct/btree-map-struct.md).

## Trait implementations

```rust
impl<K, V, R, F, A> Debug for ExtractIf<'_, K, V, R, F, A> where K: Debug, V: Debug, A: AllocatorClone
impl<K, V, R, F, A: AllocatorClone> Iterator for ExtractIf<'_, K, V, R, F, A> where K: PartialOrd, R: RangeBounds<K>, F: FnMut(&K, &mut V) -> bool
impl<K, V, R, F> FusedIterator for ExtractIf<'_, K, V, R, F> where K: PartialOrd, R: RangeBounds<K>, F: FnMut(&K, &mut V) -> bool
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L2139).

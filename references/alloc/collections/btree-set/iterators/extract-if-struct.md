# `std::collections::btree_set::ExtractIf` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed; use `retain` or `extract_if().for_each(drop)` to remove and discard elements"]
pub struct ExtractIf<'a, T, R, F, A: AllocatorClone = Global> { /* private fields */ }
```

`std::collections::btree_set::ExtractIf`, also `alloc::collections::btree_set::ExtractIf`. Stable since 1.91.0.

This `struct` is created by the [`extract_if`](../btree-set-struct/extract-if.md) method on [`BTreeSet`](../btree-set-struct/btree-set-struct.md).

## Trait implementations

```rust
impl<T, R, F, A> Debug for ExtractIf<'_, T, R, F, A> where T: Debug, A: AllocatorClone
impl<T, R, F, A: AllocatorClone> Iterator for ExtractIf<'_, T, R, F, A> where T: PartialOrd, R: RangeBounds<T>, F: FnMut(&T) -> bool
impl<T, R, F, A: AllocatorClone> FusedIterator for ExtractIf<'_, T, R, F, A> where T: PartialOrd, R: RangeBounds<T>, F: FnMut(&T) -> bool
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set.rs#L1556).

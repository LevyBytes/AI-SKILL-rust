# `std::collections::hash_set::IntoIter` struct

```rust
pub struct IntoIter<K, A: Allocator = Global> { /* private fields */ }
```

`std::collections::hash_set::IntoIter`. Stable since 1.0.0.

An owning iterator over the items of a `HashSet`.

This `struct` is created by the [`into_iter`](../../../core/iter/into-iterator-item-and-into-iter.md) method on [`HashSet`](hash-set-struct/hash-set-struct.md)
(provided by the [`IntoIterator`](../../../core/iter/into-iterator-trait.md) trait). See its documentation for more.

## Examples

```rust
use std::collections::HashSet;

let a = HashSet::from([1, 2, 3]);

let mut iter = a.into_iter();
```

## Trait implementations

```rust
impl<K> Default for IntoIter<K>
impl<K, A: Allocator> Iterator for IntoIter<K, A>
impl<K, A: Allocator> ExactSizeIterator for IntoIter<K, A>
impl<K, A: Allocator> FusedIterator for IntoIter<K, A>
impl<K: Debug, A: Allocator> Debug for IntoIter<K, A>
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/set.rs#L1469).

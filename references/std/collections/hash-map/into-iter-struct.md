# `std::collections::hash_map::IntoIter` struct

```rust
pub struct IntoIter<K, V, A: Allocator = Global> { /* private fields */ }
```

`std::collections::hash_map::IntoIter`. Stable since 1.0.0.

An owning iterator over the entries of a `HashMap`.

This `struct` is created by the [`into_iter`](../../../core/iter/into-iterator-item-and-into-iter.md) method on [`HashMap`](hash-map-struct/hash-map-struct.md)
(provided by the [`IntoIterator`](../../../core/iter/into-iterator-trait.md) trait). See its documentation for more.

## Example

```rust
use std::collections::HashMap;

let map = HashMap::from([
    ("a", 1),
]);
let iter = map.into_iter();
```

## Trait implementations

```rust
impl<K, V> Default for IntoIter<K, V>
impl<K, V, A: Allocator> Iterator for IntoIter<K, V, A>
impl<K, V, A: Allocator> ExactSizeIterator for IntoIter<K, V, A>
impl<K, V, A: Allocator> FusedIterator for IntoIter<K, V, A>
impl<K: Debug, V: Debug, A: Allocator> Debug for IntoIter<K, V, A>
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L1660).

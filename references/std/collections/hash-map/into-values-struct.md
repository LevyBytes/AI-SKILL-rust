# `std::collections::hash_map::IntoValues` struct

```rust
pub struct IntoValues<K, V, A: Allocator = Global> { /* private fields */ }
```

`std::collections::hash_map::IntoValues`. Stable since 1.54.0.

An owning iterator over the values of a `HashMap`.

This `struct` is created by the [`into_values`](hash-map-struct/values-and-into-values.md#into_values) method on [`HashMap`](hash-map-struct/hash-map-struct.md).
See its documentation for more.

## Example

```rust
use std::collections::HashMap;

let map = HashMap::from([
    ("a", 1),
]);
let iter_keys = map.into_values();
```

## Trait implementations

```rust
impl<K, V> Default for IntoValues<K, V>
impl<K, V, A: Allocator> Iterator for IntoValues<K, V, A>
impl<K, V, A: Allocator> ExactSizeIterator for IntoValues<K, V, A>
impl<K, V, A: Allocator> FusedIterator for IntoValues<K, V, A>
impl<K, V: Debug, A: Allocator> Debug for IntoValues<K, V, A>
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L1926).

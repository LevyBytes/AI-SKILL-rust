# `std::collections::hash_map::IntoKeys` struct

```rust
pub struct IntoKeys<K, V, A: Allocator = Global> { /* private fields */ }
```

`std::collections::hash_map::IntoKeys`. Stable since 1.54.0.

An owning iterator over the keys of a `HashMap`.

This `struct` is created by the [`into_keys`](hash-map-struct/keys-and-into-keys.md#into_keys) method on [`HashMap`](hash-map-struct/hash-map-struct.md).
See its documentation for more.

## Example

```rust
use std::collections::HashMap;

let map = HashMap::from([
    ("a", 1),
]);
let iter_keys = map.into_keys();
```

## Trait implementations

```rust
impl<K, V> Default for IntoKeys<K, V>
impl<K, V, A: Allocator> Iterator for IntoKeys<K, V, A>
impl<K, V, A: Allocator> ExactSizeIterator for IntoKeys<K, V, A>
impl<K, V, A: Allocator> FusedIterator for IntoKeys<K, V, A>
impl<K: Debug, V, A: Allocator> Debug for IntoKeys<K, V, A>
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L1892).

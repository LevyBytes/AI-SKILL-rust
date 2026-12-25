# `std::collections::hash_map::Keys` struct

```rust
pub struct Keys<'a, K: 'a, V: 'a> { /* private fields */ }
```

`std::collections::hash_map::Keys`. Stable since 1.0.0.

An iterator over the keys of a `HashMap`.

This `struct` is created by the [`keys`](hash-map-struct/keys-and-into-keys.md#keys) method on [`HashMap`](hash-map-struct/hash-map-struct.md). See its
documentation for more.

## Example

```rust
use std::collections::HashMap;

let map = HashMap::from([
    ("a", 1),
]);
let iter_keys = map.keys();
```

## Trait implementations

```rust
impl<K, V> Clone for Keys<'_, K, V>
impl<K, V> Default for Keys<'_, K, V>
impl<K: Debug, V> Debug for Keys<'_, K, V>
impl<'a, K, V> Iterator for Keys<'a, K, V>
impl<K, V> ExactSizeIterator for Keys<'_, K, V>
impl<K, V> FusedIterator for Keys<'_, K, V>
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L1703).

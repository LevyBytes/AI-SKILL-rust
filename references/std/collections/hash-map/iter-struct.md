# `std::collections::hash_map::Iter` struct

```rust
pub struct Iter<'a, K: 'a, V: 'a> { /* private fields */ }
```

`std::collections::hash_map::Iter`. Stable since 1.0.0.

An iterator over the entries of a `HashMap`.

This `struct` is created by the [`iter`](hash-map-struct/iter-and-iter-mut.md#iter) method on [`HashMap`](hash-map-struct/hash-map-struct.md). See its
documentation for more.

## Example

```rust
use std::collections::HashMap;

let map = HashMap::from([
    ("a", 1),
]);
let iter = map.iter();
```

## Trait implementations

```rust
impl<K, V> Clone for Iter<'_, K, V>
impl<K, V> Default for Iter<'_, K, V>
impl<K: Debug, V: Debug> Debug for Iter<'_, K, V>
impl<'a, K, V> Iterator for Iter<'a, K, V>
impl<K, V> ExactSizeIterator for Iter<'_, K, V>
impl<K, V> FusedIterator for Iter<'_, K, V>
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L1575).

# `std::collections::hash_map::Drain` struct

```rust
pub struct Drain<'a, K: 'a, V: 'a, A: Allocator = Global> { /* private fields */ }
```

`std::collections::hash_map::Drain`. Stable since 1.6.0.

A draining iterator over the entries of a `HashMap`.

This `struct` is created by the [`drain`](hash-map-struct/clear-and-drain.md#drain) method on [`HashMap`](hash-map-struct/hash-map-struct.md). See its
documentation for more.

## Example

```rust
use std::collections::HashMap;

let mut map = HashMap::from([
    ("a", 1),
]);
let iter = map.drain();
```

## Trait implementations

```rust
impl<'a, K, V, A: Allocator> Iterator for Drain<'a, K, V, A>
impl<K, V, A: Allocator> ExactSizeIterator for Drain<'_, K, V, A>
impl<K, V, A: Allocator> FusedIterator for Drain<'_, K, V, A>
impl<K, V, A: Allocator> Debug for Drain<'_, K, V, A> where K: Debug, V: Debug
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L1797).

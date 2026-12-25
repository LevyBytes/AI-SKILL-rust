# `std::collections::hash_map::ExtractIf` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed; use `retain` to remove and discard elements"]
pub struct ExtractIf<'a, K, V, F, A: Allocator = Global> { /* private fields */ }
```

`std::collections::hash_map::ExtractIf`. Stable since 1.88.0.

A draining, filtering iterator over the entries of a `HashMap`.

This `struct` is created by the [`extract_if`](hash-map-struct/retain-and-extract-if.md#extract_if) method on [`HashMap`](hash-map-struct/hash-map-struct.md).

## Example

```rust
use std::collections::HashMap;

let mut map = HashMap::from([
    ("a", 1),
]);
let iter = map.extract_if(|_k, v| *v % 2 == 0);
```

## Trait implementations

```rust
impl<K, V, F, A: Allocator> Iterator for ExtractIf<'_, K, V, F, A> where F: FnMut(&K, &mut V) -> bool
impl<K, V, F, A: Allocator> FusedIterator for ExtractIf<'_, K, V, F, A> where F: FnMut(&K, &mut V) -> bool
impl<K, V, F, A: Allocator> Debug for ExtractIf<'_, K, V, F, A> where K: Debug, V: Debug
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L1833).

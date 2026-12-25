# `HashMap`: `IntoIterator` by value

```rust
impl<K, V, S, A: Allocator> IntoIterator for HashMap<K, V, S, A> {
    fn into_iter(self) -> IntoIter<K, V, A>;
}
```

Stable since 1.0.0.

Creates a consuming iterator, that is, one that moves each key-value
pair out of the map in arbitrary order. The map cannot be used after
calling this.

## Examples

```rust
use std::collections::HashMap;

let map = HashMap::from([
    ("a", 1),
    ("b", 2),
    ("c", 3),
]);

// Not possible with .iter()
let vec: Vec<(&str, i32)> = map.into_iter().collect();
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L2071).

# `HashMap`: `clear` and `drain`

## `drain`

```rust
pub fn drain(&mut self) -> Drain<'_, K, V, A>
```

`impl<K, V, S, A: Allocator> HashMap<K, V, S, A>`. Stable since 1.6.0.

Clears the map, returning all key-value pairs as an iterator. Keeps the
allocated memory for reuse.

If the returned iterator is dropped before being fully consumed, it
drops the remaining key-value pairs. The returned iterator keeps a
mutable borrow on the map to optimize its implementation.

### Examples

```rust
use std::collections::HashMap;

let mut a = HashMap::new();
a.insert(1, "a");
a.insert(2, "b");

for (k, v) in a.drain().take(1) {
    assert!(k == 1 || k == 2);
    assert!(v == "a" || v == "b");
}

assert!(a.is_empty());
```

## `clear`

```rust
pub fn clear(&mut self)
```

`impl<K, V, S, A: Allocator> HashMap<K, V, S, A>`. Stable since 1.0.0.

Clears the map, removing all key-value pairs. Keeps the allocated memory
for reuse.

### Examples

```rust
use std::collections::HashMap;

let mut a = HashMap::new();
a.insert(1, "a");
a.clear();
assert!(a.is_empty());
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L775).

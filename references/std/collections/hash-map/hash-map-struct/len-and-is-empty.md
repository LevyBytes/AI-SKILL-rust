# `HashMap`: `len` and `is_empty`

## `len`

```rust
pub fn len(&self) -> usize
```

`impl<K, V, S, A: Allocator> HashMap<K, V, S, A>`. Stable since 1.0.0.

Returns the number of elements in the map.

### Examples

```rust
use std::collections::HashMap;

let mut a = HashMap::new();
assert_eq!(a.len(), 0);
a.insert(1, "a");
assert_eq!(a.len(), 1);
```

## `is_empty`

```rust
pub fn is_empty(&self) -> bool
```

`impl<K, V, S, A: Allocator> HashMap<K, V, S, A>`. Stable since 1.0.0.

Returns `true` if the map contains no elements.

### Examples

```rust
use std::collections::HashMap;

let mut a = HashMap::new();
assert!(a.is_empty());
a.insert(1, "a");
assert!(!a.is_empty());
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L727).

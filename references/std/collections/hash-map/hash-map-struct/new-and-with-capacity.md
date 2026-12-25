# `HashMap`: `new` and `with_capacity`

## `new`

```rust
#[must_use]
pub fn new() -> HashMap<K, V, RandomState>
```

`impl<K, V> HashMap<K, V, RandomState>`. Stable since 1.0.0.

Creates an empty `HashMap`.

The hash map is initially created with a capacity of 0, so it will not allocate until it
is first inserted into.

### Examples

```rust
use std::collections::HashMap;
let mut map: HashMap<&str, i32> = HashMap::new();
```

## `with_capacity`

```rust
#[must_use]
pub fn with_capacity(capacity: usize) -> HashMap<K, V, RandomState>
```

`impl<K, V> HashMap<K, V, RandomState>`. Stable since 1.0.0.

Creates an empty `HashMap` with at least the specified capacity.

The hash map will be able to hold at least `capacity` elements without
reallocating. This method is allowed to allocate for more elements than
`capacity`. If `capacity` is zero, the hash map will not allocate.

### Examples

```rust
use std::collections::HashMap;
let mut map: HashMap<&str, i32> = HashMap::with_capacity(10);
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L269).

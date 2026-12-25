# `hash_map::Entry`: `or_insert` and `or_default`

## `or_insert`

```rust
pub fn or_insert(self, default: V) -> &'a mut V
```

`impl<'a, K, V, A: Allocator> Entry<'a, K, V, A>`. Stable since 1.0.0.

Ensures a value is in the entry by inserting the default if empty, and returns
a mutable reference to the value in the entry.

### Examples

```rust
use std::collections::HashMap;

let mut map: HashMap<&str, u32> = HashMap::new();

map.entry("poneyland").or_insert(3);
assert_eq!(map["poneyland"], 3);

*map.entry("poneyland").or_insert(10) *= 2;
assert_eq!(map["poneyland"], 6);
```

## `or_default`

```rust
pub fn or_default(self) -> &'a mut V
```

`impl<'a, K, V: Default> Entry<'a, K, V>`. Stable since 1.28.0.

Ensures a value is in the entry by inserting the default value if empty,
and returns a mutable reference to the value in the entry.

### Examples

```rust
# fn main() {
use std::collections::HashMap;

let mut map: HashMap<&str, Option<u32>> = HashMap::new();
map.entry("poneyland").or_default();

assert_eq!(map["poneyland"], None);
# }
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L2515).

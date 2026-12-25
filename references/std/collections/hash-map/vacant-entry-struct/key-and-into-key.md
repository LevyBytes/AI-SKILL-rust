# `hash_map::VacantEntry`: `key` and `into_key`

## `key`

```rust
pub fn key(&self) -> &K
```

`impl<'a, K: 'a, V: 'a, A: Allocator> VacantEntry<'a, K, V, A>`. Stable since 1.10.0.

Gets a reference to the key that would be used when inserting a value
through the `VacantEntry`.

### Examples

```rust
use std::collections::HashMap;

let mut map: HashMap<&str, u32> = HashMap::new();
assert_eq!(map.entry("poneyland").key(), &"poneyland");
```

## `into_key`

```rust
pub fn into_key(self) -> K
```

`impl<'a, K: 'a, V: 'a, A: Allocator> VacantEntry<'a, K, V, A>`. Stable since 1.12.0.

Take ownership of the key.

### Examples

```rust
use std::collections::HashMap;
use std::collections::hash_map::Entry;

let mut map: HashMap<&str, u32> = HashMap::new();

if let Entry::Vacant(v) = map.entry("poneyland") {
    v.into_key();
}
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L2933).

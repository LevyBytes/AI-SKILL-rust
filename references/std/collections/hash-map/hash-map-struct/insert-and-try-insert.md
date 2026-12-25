# `HashMap`: `insert` and `try_insert`

## `insert`

```rust
pub fn insert(&mut self, k: K, v: V) -> Option<V>
```

`impl<K, V, S, A> HashMap<K, V, S, A> where K: Eq + Hash, S: BuildHasher, A: Allocator`. Stable since 1.0.0.

Inserts a key-value pair into the map.

If the map did not have this key present, [`None`](../../../../core/option/option-enum/option-enum.md) is returned.

If the map did have this key present, the value is updated, and the old
value is returned. The key is not updated, though; this matters for
types that can be `==` without being identical. See the [module-level
documentation](../../insert-and-complex-keys.md#insert-and-complex-keys) for more.

### Examples

```rust
use std::collections::HashMap;

let mut map = HashMap::new();
assert_eq!(map.insert(37, "a"), None);
assert_eq!(map.is_empty(), false);

map.insert(37, "b");
assert_eq!(map.insert(37, "c"), Some("b"));
assert_eq!(map[&37], "c");
```

## `try_insert`

```rust
pub fn try_insert(
    &mut self,
    key: K,
    value: V,
) -> Result<&mut V, OccupiedError<'_, K, V, A>>
```

`impl<K, V, S, A> HashMap<K, V, S, A> where K: Eq + Hash, S: BuildHasher, A: Allocator`. Nightly-only: `map_try_insert`.

Tries to insert a key-value pair into the map, and returns
a mutable reference to the value in the entry.

If the map already had this key present, nothing is updated, and
an error containing the occupied entry, key, and the value is returned.

### Examples

Basic usage:

```rust
#![feature(map_try_insert)]

use std::collections::HashMap;

let mut map = HashMap::new();
assert_eq!(map.try_insert(37, "a").unwrap(), &"a");

let err = map.try_insert(37, "b").unwrap_err();
assert_eq!(err.entry.key(), &37);
assert_eq!(err.entry.get(), &"a");
assert_eq!(err.key, 37);
assert_eq!(err.value, "b");
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L1332).

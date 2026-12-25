# `BTreeMap`: iterating over keys with `keys` and `into_keys`

## `into_keys`

```rust
pub fn into_keys(self) -> IntoKeys<K, V, A>
```

`impl<K, V, A: AllocatorClone> BTreeMap<K, V, A>`. Stable since 1.54.0.

Creates a consuming iterator visiting all the keys, in sorted order.
The map cannot be used after calling this.
The iterator element type is `K`.

### Examples

```rust
use std::collections::BTreeMap;

let mut a = BTreeMap::new();
a.insert(2, "b");
a.insert(1, "a");

let keys: Vec<i32> = a.into_keys().collect();
assert_eq!(keys, [1, 2]);
```

## `keys`

```rust
pub fn keys(&self) -> Keys<'_, K, V>
```

`impl<K, V, A: AllocatorClone> BTreeMap<K, V, A>`. Stable since 1.0.0.

Gets an iterator over the keys of the map, in sorted order.

### Examples

```rust
use std::collections::BTreeMap;

let mut a = BTreeMap::new();
a.insert(2, "b");
a.insert(1, "a");

let keys: Vec<_> = a.keys().cloned().collect();
assert_eq!(keys, [1, 2]);
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L1683).

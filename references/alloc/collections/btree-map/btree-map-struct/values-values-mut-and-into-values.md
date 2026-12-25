# `BTreeMap`: iterating over values with `values`, `values_mut` and `into_values`

## `into_values`

```rust
pub fn into_values(self) -> IntoValues<K, V, A>
```

`impl<K, V, A: AllocatorClone> BTreeMap<K, V, A>`. Stable since 1.54.0.

Creates a consuming iterator visiting all the values, in order by key.
The map cannot be used after calling this.
The iterator element type is `V`.

### Examples

```rust
use std::collections::BTreeMap;

let mut a = BTreeMap::new();
a.insert(1, "hello");
a.insert(2, "goodbye");

let values: Vec<&str> = a.into_values().collect();
assert_eq!(values, ["hello", "goodbye"]);
```

## `values`

```rust
pub fn values(&self) -> Values<'_, K, V>
```

`impl<K, V, A: AllocatorClone> BTreeMap<K, V, A>`. Stable since 1.0.0.

Gets an iterator over the values of the map, in order by key.

### Examples

```rust
use std::collections::BTreeMap;

let mut a = BTreeMap::new();
a.insert(1, "hello");
a.insert(2, "goodbye");

let values: Vec<&str> = a.values().cloned().collect();
assert_eq!(values, ["hello", "goodbye"]);
```

## `values_mut`

```rust
pub fn values_mut(&mut self) -> ValuesMut<'_, K, V>
```

`impl<K, V, A: AllocatorClone> BTreeMap<K, V, A>`. Stable since 1.10.0.

Gets a mutable iterator over the values of the map, in order by key.

### Examples

```rust
use std::collections::BTreeMap;

let mut a = BTreeMap::new();
a.insert(1, String::from("hello"));
a.insert(2, String::from("goodbye"));

for value in a.values_mut() {
    value.push_str("!");
}

let values: Vec<String> = a.values().cloned().collect();
assert_eq!(values, [String::from("hello!"),
                    String::from("goodbye!")]);
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map.rs#L1705).

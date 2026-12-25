# `std::collections::btree_map::Entry`: filling a vacant entry with `or_insert`, `or_insert_with`, `or_insert_with_key` and `or_default`

## `or_insert`

```rust
pub fn or_insert(self, default: V) -> &'a mut V
```

`impl<'a, K: Ord, V, A: AllocatorClone> Entry<'a, K, V, A>`. Stable since 1.0.0.

Ensures a value is in the entry by inserting the default if empty, and returns
a mutable reference to the value in the entry.

### Examples

```rust
use std::collections::BTreeMap;

let mut map: BTreeMap<&str, usize> = BTreeMap::new();
map.entry("poneyland").or_insert(12);

assert_eq!(map["poneyland"], 12);
```

## `or_insert_with`

```rust
pub fn or_insert_with<F: FnOnce() -> V>(self, default: F) -> &'a mut V
```

`impl<'a, K: Ord, V, A: AllocatorClone> Entry<'a, K, V, A>`. Stable since 1.0.0.

Ensures a value is in the entry by inserting the result of the default function if empty,
and returns a mutable reference to the value in the entry.

### Examples

```rust
use std::collections::BTreeMap;

let mut map: BTreeMap<&str, String> = BTreeMap::new();
let s = "hoho".to_string();

map.entry("poneyland").or_insert_with(|| s);

assert_eq!(map["poneyland"], "hoho".to_string());
```

## `or_insert_with_key`

```rust
pub fn or_insert_with_key<F: FnOnce(&K) -> V>(self, default: F) -> &'a mut V
```

`impl<'a, K: Ord, V, A: AllocatorClone> Entry<'a, K, V, A>`. Stable since 1.50.0.

Ensures a value is in the entry by inserting, if empty, the result of the default function.

This method allows for generating key-derived values for insertion by providing the default
function a reference to the key that was moved during the `.entry(key)` method call.

The reference to the moved key is provided so that cloning or copying the key is
unnecessary, unlike with `.or_insert_with(|| ... )`.

### Examples

```rust
use std::collections::BTreeMap;

let mut map: BTreeMap<&str, usize> = BTreeMap::new();

map.entry("poneyland").or_insert_with_key(|key| key.chars().count());

assert_eq!(map["poneyland"], 9);
```

## `or_default`

```rust
pub fn or_default(self) -> &'a mut V
```

`impl<'a, K: Ord, V: Default, A: AllocatorClone> Entry<'a, K, V, A>`. Stable since 1.28.0.

Ensures a value is in the entry by inserting the default value if empty,
and returns a mutable reference to the value in the entry.

### Examples

```rust
use std::collections::BTreeMap;

let mut map: BTreeMap<&str, Option<usize>> = BTreeMap::new();
map.entry("poneyland").or_default();

assert_eq!(map["poneyland"], None);
```

Source: [`entry.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map/entry.rs#L144).

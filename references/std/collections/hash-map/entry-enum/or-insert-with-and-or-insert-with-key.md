# `hash_map::Entry`: `or_insert_with` and `or_insert_with_key`

## `or_insert_with`

```rust
pub fn or_insert_with<F: FnOnce() -> V>(self, default: F) -> &'a mut V
```

`impl<'a, K, V, A: Allocator> Entry<'a, K, V, A>`. Stable since 1.0.0.

Ensures a value is in the entry by inserting the result of the default function if empty,
and returns a mutable reference to the value in the entry.

### Examples

```rust
use std::collections::HashMap;

let mut map = HashMap::new();
let value = "hoho";

map.entry("poneyland").or_insert_with(|| value);

assert_eq!(map["poneyland"], "hoho");
```

## `or_insert_with_key`

```rust
pub fn or_insert_with_key<F: FnOnce(&K) -> V>(self, default: F) -> &'a mut V
```

`impl<'a, K, V, A: Allocator> Entry<'a, K, V, A>`. Stable since 1.50.0.

Ensures a value is in the entry by inserting, if empty, the result of the default function.
This method allows for generating key-derived values for insertion by providing the default
function a reference to the key that was moved during the `.entry(key)` method call.

The reference to the moved key is provided so that cloning or copying the key is
unnecessary, unlike with `.or_insert_with(|| ... )`.

### Examples

```rust
use std::collections::HashMap;

let mut map: HashMap<&str, usize> = HashMap::new();

map.entry("poneyland").or_insert_with_key(|key| key.chars().count());

assert_eq!(map["poneyland"], 9);
```

Source: [`map.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/map.rs#L2539).

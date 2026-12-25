# `std::collections::btree_map::Entry`: fallible defaults with `or_try_insert_with` and `or_try_insert_with_key`

## `or_try_insert_with`

```rust
pub fn or_try_insert_with<F: FnOnce() -> Result<V, E>, E>(
    self,
    default: F,
) -> Result<&'a mut V, E>
```

`impl<'a, K: Ord, V, A: AllocatorClone> Entry<'a, K, V, A>`. Nightly-only: `try_entry`.

Ensures a value is in the entry by inserting the result of a fallible default function
if empty, and returns a mutable reference to the value in the entry.

This method works identically to [`or_insert_with`](or-insert-or-insert-with-and-or-default.md#or_insert_with) except that the default function
should return a `Result` and, in the case of an error, the error is propagated.

### Examples

```rust
#![feature(try_entry)]
# fn main() -> Result<(), std::num::ParseIntError> {
use std::collections::BTreeMap;

let mut map: BTreeMap<&str, usize> = BTreeMap::new();
let value = "42";

map.entry("poneyland").or_try_insert_with(|| value.parse())?;

assert_eq!(map["poneyland"], 42);
# Ok(())
# }
```

## `or_try_insert_with_key`

```rust
pub fn or_try_insert_with_key<F: FnOnce(&K) -> Result<V, E>, E>(
    self,
    default: F,
) -> Result<&'a mut V, E>
```

`impl<'a, K: Ord, V, A: AllocatorClone> Entry<'a, K, V, A>`. Nightly-only: `try_entry`.

[Default function that is given a reference to the key](../../../../std/collections/hash-map/entry-enum/or-insert-with-and-or-insert-with-key.md#or_insert_with_key).

This method works identically to [`or_insert_with_key`](or-insert-or-insert-with-and-or-default.md#or_insert_with_key) except that the default function
should return a `Result` and, in the case of an error, the error is propagated.

### Examples

```rust
#![feature(try_entry)]
# fn main() -> Result<(), std::num::ParseIntError> {
use std::collections::BTreeMap;

let mut map: BTreeMap<&str, usize> = BTreeMap::new();

map.entry("42").or_try_insert_with_key(|key| key.parse())?;

assert_eq!(map["42"], 42);
# Ok(())
# }
```

Source: [`entry.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/map/entry.rs#L197).

# `hash_set::Entry`: `insert` and `or_insert`

## `insert`

```rust
pub fn insert(self) -> OccupiedEntry<'a, T, S, A>
where
    T: Hash,
    S: BuildHasher,
```

`impl<'a, T, S, A: Allocator> Entry<'a, T, S, A>`. Nightly-only: `hash_set_entry`.

Sets the value of the entry, and returns an OccupiedEntry.

### Examples

```rust
#![feature(hash_set_entry)]

use std::collections::HashSet;

let mut set = HashSet::new();
let entry = set.entry("horseyland").insert();

assert_eq!(entry.get(), &"horseyland");
```

## `or_insert`

```rust
pub fn or_insert(self)
where
    T: Hash,
    S: BuildHasher,
```

`impl<'a, T, S, A: Allocator> Entry<'a, T, S, A>`. Nightly-only: `hash_set_entry`.

Ensures a value is in the entry by inserting if it was vacant.

### Examples

```rust
#![feature(hash_set_entry)]

use std::collections::HashSet;

let mut set = HashSet::new();

// nonexistent key
set.entry("poneyland").or_insert();
assert!(set.contains("poneyland"));

// existing key
set.entry("poneyland").or_insert();
assert!(set.contains("poneyland"));
assert_eq!(set.len(), 1);
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/set.rs#L2314).

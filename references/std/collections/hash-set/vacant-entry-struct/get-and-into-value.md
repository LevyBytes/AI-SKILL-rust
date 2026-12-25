# `hash_set::VacantEntry`: `get` and `into_value`

## `get`

```rust
pub fn get(&self) -> &T
```

`impl<'a, T, S, A: Allocator> VacantEntry<'a, T, S, A>`. Nightly-only: `hash_set_entry`.

Gets a reference to the value that would be used when inserting
through the `VacantEntry`.

### Examples

```rust
#![feature(hash_set_entry)]

use std::collections::HashSet;

let mut set = HashSet::new();
assert_eq!(set.entry("poneyland").get(), &"poneyland");
```

## `into_value`

```rust
pub fn into_value(self) -> T
```

`impl<'a, T, S, A: Allocator> VacantEntry<'a, T, S, A>`. Nightly-only: `hash_set_entry`.

Take ownership of the value.

### Examples

```rust
#![feature(hash_set_entry)]

use std::collections::hash_set::{Entry, HashSet};

let mut set = HashSet::new();

match set.entry("poneyland") {
    Entry::Occupied(_) => panic!(),
    Entry::Vacant(v) => assert_eq!(v.into_value(), "poneyland"),
}
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/set.rs#L2457).

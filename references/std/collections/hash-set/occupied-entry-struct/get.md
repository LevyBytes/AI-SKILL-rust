# `std::collections::hash_set::OccupiedEntry`: `get`

```rust
pub fn get(&self) -> &T
```

`impl<T, S, A: Allocator> OccupiedEntry<'_, T, S, A>`. Nightly-only: `hash_set_entry`.

Gets a reference to the value in the entry.

## Examples

```rust
#![feature(hash_set_entry)]

use std::collections::hash_set::{Entry, HashSet};

let mut set = HashSet::new();
set.entry("poneyland").or_insert();

match set.entry("poneyland") {
    Entry::Vacant(_) => panic!(),
    Entry::Occupied(entry) => assert_eq!(entry.get(), &"poneyland"),
}
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/set.rs#L2404).

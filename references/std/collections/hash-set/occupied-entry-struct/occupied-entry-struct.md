# `std::collections::hash_set::OccupiedEntry` struct

`std::collections::hash_set::OccupiedEntry`.

```rust
pub struct OccupiedEntry<'a, T, S, A: Allocator = Global> { /* private fields */ }
```

Nightly-only: `hash_set_entry`.

A view into an occupied entry in a `HashSet`.
It is part of the [`Entry`](../entry-enum/entry-enum.md) enum.

## Examples

```rust
#![feature(hash_set_entry)]

use std::collections::hash_set::{Entry, HashSet};

let mut set = HashSet::new();
set.extend(["a", "b", "c"]);

let _entry_o = set.entry("a").insert();
assert_eq!(set.len(), 3);

// Existing key
match set.entry("a") {
    Entry::Vacant(_) => unreachable!(),
    Entry::Occupied(view) => {
        assert_eq!(view.get(), &"a");
    }
}

assert_eq!(set.len(), 3);

// Existing key (take)
match set.entry("c") {
    Entry::Vacant(_) => unreachable!(),
    Entry::Occupied(view) => {
        assert_eq!(view.remove(), "c");
    }
}
assert_eq!(set.get(&"c"), None);
assert_eq!(set.len(), 2);
```

## Trait implementations

```rust
impl<T: Debug, S, A: Allocator> Debug for OccupiedEntry<'_, T, S, A>
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/set.rs#L2236).

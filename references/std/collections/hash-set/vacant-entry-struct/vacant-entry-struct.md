# `std::collections::hash_set::VacantEntry` struct

`std::collections::hash_set::VacantEntry`.

```rust
pub struct VacantEntry<'a, T, S, A: Allocator = Global> { /* private fields */ }
```

Nightly-only: `hash_set_entry`.

A view into a vacant entry in a `HashSet`.
It is part of the [`Entry`](../entry-enum/entry-enum.md) enum.

## Examples

```rust
#![feature(hash_set_entry)]

use std::collections::hash_set::{Entry, HashSet};

let mut set = HashSet::<&str>::new();

let entry_v = match set.entry("a") {
    Entry::Vacant(view) => view,
    Entry::Occupied(_) => unreachable!(),
};
entry_v.insert();
assert!(set.contains("a") && set.len() == 1);

// Nonexistent key (insert)
match set.entry("b") {
    Entry::Vacant(view) => view.insert(),
    Entry::Occupied(_) => unreachable!(),
}
assert!(set.contains("b") && set.len() == 2);
```

## Trait implementations

```rust
impl<T: Debug, S, A: Allocator> Debug for VacantEntry<'_, T, S, A>
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/set.rs#L2281).

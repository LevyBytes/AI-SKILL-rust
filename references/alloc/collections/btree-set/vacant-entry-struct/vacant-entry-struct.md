# `std::collections::btree_set::VacantEntry` struct

`std::collections::btree_set::VacantEntry`, also `alloc::collections::btree_set::VacantEntry`.

```rust
pub struct VacantEntry<'a, T, A: AllocatorClone = Global> { /* private fields */ }
```

Nightly-only: `btree_set_entry`.

A view into a vacant entry in a `BTreeSet`.
It is part of the [`Entry`](../entry-enum/entry-enum.md) enum.

## Examples

```rust
#![feature(btree_set_entry)]

use std::collections::btree_set::{Entry, BTreeSet};

let mut set = BTreeSet::<&str>::new();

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
impl<T: Debug + Ord, A: AllocatorClone> Debug for VacantEntry<'_, T, A>
```

Source: [`entry.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set/entry.rs#L175).

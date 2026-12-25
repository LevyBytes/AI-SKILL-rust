# `std::collections::btree_set::OccupiedEntry` struct

`std::collections::btree_set::OccupiedEntry`, also `alloc::collections::btree_set::OccupiedEntry`.

```rust
pub struct OccupiedEntry<'a, T, A: AllocatorClone = Global> { /* private fields */ }
```

Nightly-only: `btree_set_entry`.

A view into an occupied entry in a `BTreeSet`.
It is part of the [`Entry`](../entry-enum/entry-enum.md) enum.

## Examples

```rust
#![feature(btree_set_entry)]

use std::collections::btree_set::{Entry, BTreeSet};

let mut set = BTreeSet::new();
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
impl<T: Debug + Ord, A: AllocatorClone> Debug for OccupiedEntry<'_, T, A>
```

Source: [`entry.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set/entry.rs#L133).

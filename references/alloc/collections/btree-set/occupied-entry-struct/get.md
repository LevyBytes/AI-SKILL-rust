# `std::collections::btree_set::OccupiedEntry`: `get`

```rust
pub fn get(&self) -> &T
```

`impl<'a, T: Ord, A: AllocatorClone> OccupiedEntry<'a, T, A>`. Nightly-only: `btree_set_entry`.

Gets a reference to the value in the entry.

## Examples

```rust
#![feature(btree_set_entry)]

use std::collections::btree_set::{Entry, BTreeSet};

let mut set = BTreeSet::new();
set.entry("poneyland").or_insert();

match set.entry("poneyland") {
    Entry::Vacant(_) => panic!(),
    Entry::Occupied(entry) => assert_eq!(entry.get(), &"poneyland"),
}
```

Source: [`entry.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set/entry.rs#L289).

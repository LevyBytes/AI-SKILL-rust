# `std::collections::btree_set::OccupiedEntry`: `remove`

```rust
pub fn remove(self) -> T
```

`impl<'a, T: Ord, A: AllocatorClone> OccupiedEntry<'a, T, A>`. Nightly-only: `btree_set_entry`.

Takes the value out of the entry, and returns it.

## Examples

```rust
#![feature(btree_set_entry)]

use std::collections::BTreeSet;
use std::collections::btree_set::Entry;

let mut set = BTreeSet::new();
set.entry("poneyland").or_insert();

if let Entry::Occupied(o) = set.entry("poneyland") {
    assert_eq!(o.remove(), "poneyland");
}

assert_eq!(set.contains("poneyland"), false);
```

Source: [`entry.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set/entry.rs#L314).

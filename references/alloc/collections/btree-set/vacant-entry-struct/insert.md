# `std::collections::btree_set::VacantEntry`: `insert`

```rust
pub fn insert(self)
```

`impl<'a, T: Ord, A: AllocatorClone> VacantEntry<'a, T, A>`. Nightly-only: `btree_set_entry`.

Sets the value of the entry with the VacantEntry's value.

## Examples

```rust
#![feature(btree_set_entry)]

use std::collections::BTreeSet;
use std::collections::btree_set::Entry;

let mut set = BTreeSet::new();

if let Entry::Vacant(o) = set.entry("poneyland") {
    o.insert();
}
assert!(set.contains("poneyland"));
```

Source: [`entry.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set/entry.rs#L380).

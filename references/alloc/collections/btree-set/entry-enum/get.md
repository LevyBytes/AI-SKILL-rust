# `std::collections::btree_set::Entry`: `get`

```rust
pub fn get(&self) -> &T
```

`impl<'a, T: Ord, A: AllocatorClone> Entry<'a, T, A>`. Nightly-only: `btree_set_entry`.

Returns a reference to this entry's value.

## Examples

```rust
#![feature(btree_set_entry)]

use std::collections::BTreeSet;

let mut set = BTreeSet::new();
set.entry("poneyland").or_insert();

// existing key
assert_eq!(set.entry("poneyland").get(), &"poneyland");
// nonexistent key
assert_eq!(set.entry("horseland").get(), &"horseland");
```

Source: [`entry.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set/entry.rs#L261).

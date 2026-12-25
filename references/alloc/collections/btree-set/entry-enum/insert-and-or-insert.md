# `std::collections::btree_set::Entry`: adding the element with `insert` and `or_insert`

## `insert`

```rust
pub fn insert(self) -> OccupiedEntry<'a, T, A>
```

`impl<'a, T: Ord, A: AllocatorClone> Entry<'a, T, A>`. Nightly-only: `btree_set_entry`.

Sets the value of the entry, and returns an `OccupiedEntry`.

### Examples

```rust
#![feature(btree_set_entry)]

use std::collections::BTreeSet;

let mut set = BTreeSet::new();
let entry = set.entry("horseyland").insert();

assert_eq!(entry.get(), &"horseyland");
```

## `or_insert`

```rust
pub fn or_insert(self)
```

`impl<'a, T: Ord, A: AllocatorClone> Entry<'a, T, A>`. Nightly-only: `btree_set_entry`.

Ensures a value is in the entry by inserting if it was vacant.

### Examples

```rust
#![feature(btree_set_entry)]

use std::collections::BTreeSet;

let mut set = BTreeSet::new();

// nonexistent key
set.entry("poneyland").or_insert();
assert!(set.contains("poneyland"));

// existing key
set.entry("poneyland").or_insert();
assert!(set.contains("poneyland"));
assert_eq!(set.len(), 1);
```

Source: [`entry.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set/entry.rs#L207).

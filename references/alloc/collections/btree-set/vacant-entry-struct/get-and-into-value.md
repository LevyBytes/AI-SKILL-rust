# `std::collections::btree_set::VacantEntry`: the unused value with `get` and `into_value`

## `get`

```rust
pub fn get(&self) -> &T
```

`impl<'a, T: Ord, A: AllocatorClone> VacantEntry<'a, T, A>`. Nightly-only: `btree_set_entry`.

Gets a reference to the value that would be used when inserting
through the `VacantEntry`.

### Examples

```rust
#![feature(btree_set_entry)]

use std::collections::BTreeSet;

let mut set = BTreeSet::new();
assert_eq!(set.entry("poneyland").get(), &"poneyland");
```

## `into_value`

```rust
pub fn into_value(self) -> T
```

`impl<'a, T: Ord, A: AllocatorClone> VacantEntry<'a, T, A>`. Nightly-only: `btree_set_entry`.

Take ownership of the value.

### Examples

```rust
#![feature(btree_set_entry)]

use std::collections::btree_set::{Entry, BTreeSet};

let mut set = BTreeSet::new();

match set.entry("poneyland") {
    Entry::Occupied(_) => panic!(),
    Entry::Vacant(v) => assert_eq!(v.into_value(), "poneyland"),
}
```

Source: [`entry.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set/entry.rs#L335).

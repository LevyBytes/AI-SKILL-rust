# `std::collections::btree_set::Entry` enum

`std::collections::btree_set::Entry`, also `alloc::collections::btree_set::Entry`.

```rust
pub enum Entry<'a, T, A: AllocatorClone = Global> {
    Occupied(OccupiedEntry<'a, T, A>),
    Vacant(VacantEntry<'a, T, A>),
}
```

Nightly-only: `btree_set_entry`.

A view into a single entry in a set, which may either be vacant or occupied.

This `enum` is constructed from the [`entry`](../btree-set-struct/entry.md) method on [`BTreeSet`](../btree-set-struct/btree-set-struct.md).

## Examples

```rust
#![feature(btree_set_entry)]

use std::collections::btree_set::BTreeSet;

let mut set = BTreeSet::new();
set.extend(["a", "b", "c"]);
assert_eq!(set.len(), 3);

// Existing value (insert)
let entry = set.entry("a");
let _raw_o = entry.insert();
assert_eq!(set.len(), 3);
// Nonexistent value (insert)
set.entry("d").insert();

// Existing value (or_insert)
set.entry("b").or_insert();
// Nonexistent value (or_insert)
set.entry("e").or_insert();

println!("Our BTreeSet: {:?}", set);
assert!(set.iter().eq(&["a", "b", "c", "d", "e"]));
```

## Variants

**`Occupied`**: An occupied entry.

#### Examples

```rust
#![feature(btree_set_entry)]

use std::collections::btree_set::{Entry, BTreeSet};

let mut set = BTreeSet::from(["a", "b"]);

match set.entry("a") {
    Entry::Vacant(_) => unreachable!(),
    Entry::Occupied(_) => { }
}
```

**`Vacant`**: A vacant entry.

#### Examples

```rust
#![feature(btree_set_entry)]

use std::collections::btree_set::{Entry, BTreeSet};

let mut set = BTreeSet::new();

match set.entry("a") {
    Entry::Occupied(_) => unreachable!(),
    Entry::Vacant(_) => { }
}
```

## Trait implementations

```rust
impl<T: Debug + Ord, A: AllocatorClone> Debug for Entry<'_, T, A>
```

Source: [`entry.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set/entry.rs#L42).

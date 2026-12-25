# `std::collections::hash_set::Entry` enum

`std::collections::hash_set::Entry`.

```rust
pub enum Entry<'a, T, S, A: Allocator = Global> {
    Occupied(OccupiedEntry<'a, T, S, A>),
    Vacant(VacantEntry<'a, T, S, A>),
}
```

Nightly-only: `hash_set_entry`.

A view into a single entry in a set, which may either be vacant or occupied.

This `enum` is constructed from the [`entry`](../hash-set-struct/entry.md) method on [`HashSet`](../hash-set-struct/hash-set-struct.md).

## Examples

```rust
#![feature(hash_set_entry)]

use std::collections::hash_set::HashSet;

let mut set = HashSet::new();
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

println!("Our HashSet: {:?}", set);

let mut vec: Vec<_> = set.iter().copied().collect();
// The `Iter` iterator produces items in arbitrary order, so the
// items must be sorted to test them against a sorted array.
vec.sort_unstable();
assert_eq!(vec, ["a", "b", "c", "d", "e"]);
```

## Variants

**`Occupied`**: An occupied entry.

#### Examples

```rust
#![feature(hash_set_entry)]

use std::collections::hash_set::{Entry, HashSet};

let mut set = HashSet::from(["a", "b"]);

match set.entry("a") {
    Entry::Vacant(_) => unreachable!(),
    Entry::Occupied(_) => { }
}
```

**`Vacant`**: A vacant entry.

#### Examples

```rust
#![feature(hash_set_entry)]

use std::collections::hash_set::{Entry, HashSet};

let mut set = HashSet::new();

match set.entry("a") {
    Entry::Occupied(_) => unreachable!(),
    Entry::Vacant(_) => { }
}
```

## Trait implementations

```rust
impl<T: Debug, S, A: Allocator> Debug for Entry<'_, T, S, A>
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/set.rs#L2144).

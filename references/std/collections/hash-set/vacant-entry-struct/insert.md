# `std::collections::hash_set::VacantEntry`: `insert`

```rust
pub fn insert(self)
where
    T: Hash,
    S: BuildHasher,
```

`impl<'a, T, S, A: Allocator> VacantEntry<'a, T, S, A>`. Nightly-only: `hash_set_entry`.

Sets the value of the entry with the VacantEntry's value.

## Examples

```rust
#![feature(hash_set_entry)]

use std::collections::HashSet;
use std::collections::hash_set::Entry;

let mut set = HashSet::new();

if let Entry::Vacant(o) = set.entry("poneyland") {
    o.insert();
}
assert!(set.contains("poneyland"));
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/set.rs#L2502).

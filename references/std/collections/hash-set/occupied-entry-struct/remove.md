# `std::collections::hash_set::OccupiedEntry`: `remove`

```rust
pub fn remove(self) -> T
```

`impl<T, S, A: Allocator> OccupiedEntry<'_, T, S, A>`. Nightly-only: `hash_set_entry`.

Takes the value out of the entry, and returns it.
Keeps the allocated memory for reuse.

## Examples

```rust
#![feature(hash_set_entry)]

use std::collections::HashSet;
use std::collections::hash_set::Entry;

let mut set = HashSet::new();
// The set is empty
assert!(set.is_empty() && set.capacity() == 0);

set.entry("poneyland").or_insert();
let capacity_before_remove = set.capacity();

if let Entry::Occupied(o) = set.entry("poneyland") {
    assert_eq!(o.remove(), "poneyland");
}

assert_eq!(set.contains("poneyland"), false);
// Now set hold none elements but capacity is equal to the old one
assert!(set.len() == 0 && set.capacity() == capacity_before_remove);
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/set.rs#L2436).

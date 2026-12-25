# `std::collections::hash_set::Entry`: `get`

```rust
pub fn get(&self) -> &T
```

`impl<'a, T, S, A: Allocator> Entry<'a, T, S, A>`. Nightly-only: `hash_set_entry`.

Returns a reference to this entry's value.

## Examples

```rust
#![feature(hash_set_entry)]

use std::collections::HashSet;

let mut set = HashSet::new();
set.entry("poneyland").or_insert();

// existing key
assert_eq!(set.entry("poneyland").get(), &"poneyland");
// nonexistent key
assert_eq!(set.entry("horseland").get(), &"horseland");
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/set.rs#L2376).

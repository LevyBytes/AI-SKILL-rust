# `Arc`: `ptr_eq`

```rust
#[must_use]
pub fn ptr_eq(this: &Self, other: &Self) -> bool
```

`impl<T: ?Sized, A: Allocator> Arc<T, A>`. Stable since 1.17.0.

Returns `true` if the two `Arc`s point to the same allocation in a vein similar to
[`ptr::eq`](../../../core/ptr/eq-and-addr-eq.md). This function ignores the metadata of  `dyn Trait` pointers.

## Examples

```rust
use std::sync::Arc;

let five = Arc::new(5);
let same_five = Arc::clone(&five);
let other_five = Arc::new(5);

assert!(Arc::ptr_eq(&five, &same_five));
assert!(!Arc::ptr_eq(&five, &other_five));
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L2275).

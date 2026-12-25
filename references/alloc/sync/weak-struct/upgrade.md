# `std::sync::Weak`: `upgrade`

```rust
#[must_use = "this returns a new `Arc`, without modifying the original weak pointer"]
pub fn upgrade(&self) -> Option<Arc<T, A>>
where
    A: AllocatorClone,
```

`impl<T: ?Sized, A: Allocator> Weak<T, A>`. Stable since 1.4.0.

Attempts to upgrade the `Weak` pointer to an [`Arc`](../arc-struct/arc-struct.md), delaying
dropping of the inner value if successful.

Returns [`None`](../../../core/option/option-enum/option-enum.md) in the following cases:

1. The inner value has since been dropped or moved out.

2. This `Weak` does not point to an allocation.

3. The owning reference this `Weak` is associated with is either not fully-constructed or does not allow an upgrade.

## Examples

```rust
use std::sync::Arc;

let five = Arc::new(5);

let weak_five = Arc::downgrade(&five);

let strong_five: Option<Arc<_>> = weak_five.upgrade();
assert!(strong_five.is_some());

// Destroy all strong pointers.
drop(strong_five);
drop(five);

assert!(weak_five.upgrade().is_none());
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L3435).

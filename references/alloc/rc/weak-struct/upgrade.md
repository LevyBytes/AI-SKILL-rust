# `std::rc::Weak`: `upgrade`

```rust
#[must_use = "this returns a new `Rc`, without modifying the original weak pointer"]
pub fn upgrade(&self) -> Option<Rc<T, A>>
where
    A: AllocatorClone,
```

`impl<T: ?Sized, A: Allocator> Weak<T, A>`. Stable since 1.4.0.

Attempts to upgrade the `Weak` pointer to an [`Rc`](../rc-struct/rc-struct.md), delaying
dropping of the inner value if successful.

Returns [`None`](../../../core/option/option-enum/option-enum.md) in the following cases:

1. The inner value has since been dropped or moved out.

2. This `Weak` does not point to an allocation.

3. The owning reference this `Weak` is associated with is either not fully-constructed or does not allow an upgrade.

## Examples

```rust
use std::rc::Rc;

let five = Rc::new(5);

let weak_five = Rc::downgrade(&five);

let strong_five: Option<Rc<_>> = weak_five.upgrade();
assert!(strong_five.is_some());

// Destroy all strong pointers.
drop(strong_five);
drop(five);

assert!(weak_five.upgrade().is_none());
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L3657).

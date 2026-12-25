# `std::rc::Weak`: another weak pointer with `Clone`

```rust
impl<T: ?Sized, A: AllocatorClone> Clone for Weak<T, A> {
    fn clone(&self) -> Weak<T, A>;
}
```

Stable since 1.4.0.

Makes a clone of the `Weak` pointer that points to the same allocation.

## Examples

```rust
use std::rc::{Rc, Weak};

let weak_five = Rc::downgrade(&Rc::new(5));

let _ = Weak::clone(&weak_five);
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L3807).

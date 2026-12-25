# `Rc`: another owner with `Clone`

```rust
impl<T: ?Sized, A: AllocatorClone> Clone for Rc<T, A> {
    fn clone(&self) -> Self;
}
```

Stable since 1.0.0.

Makes a clone of the `Rc` pointer.

This creates another pointer to the same allocation, increasing the
strong reference count.

## Examples

```rust
use std::rc::Rc;

let five = Rc::new(5);

let _ = Rc::clone(&five);
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L2608).

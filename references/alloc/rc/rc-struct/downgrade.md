# `Rc`: `downgrade`

```rust
#[must_use = "this returns a new `Weak` pointer, without modifying the original `Rc`"]
pub fn downgrade(this: &Self) -> Weak<T, A>
where
    A: AllocatorClone,
```

`impl<T: ?Sized, A: Allocator> Rc<T, A>`. Stable since 1.4.0.

Creates a new [`Weak`](../weak-struct/weak-struct.md) pointer to this allocation.

## Examples

```rust
use std::rc::Rc;

let five = Rc::new(5);

let weak_five = Rc::downgrade(&five);
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L1855).

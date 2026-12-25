# `UnsafeCell`: `get_mut`

```rust
pub const fn get_mut(&mut self) -> &mut T
```

`impl<T: ?Sized> UnsafeCell<T>`. Stable since 1.50.0; const since 1.83.0.

Returns a mutable reference to the underlying data.

This call borrows the `UnsafeCell` mutably (at compile-time) which
guarantees that we possess the only reference.

## Examples

```rust
use std::cell::UnsafeCell;

let mut c = UnsafeCell::new(5);
*c.get_mut() += 1;

assert_eq!(*c.get_mut(), 6);
```

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L2458).

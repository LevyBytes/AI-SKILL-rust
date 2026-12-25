# `CovariantUnsafeCell`: `get_mut`

```rust
pub const fn get_mut(&mut self) -> &mut T
```

`impl<T: ?Sized> CovariantUnsafeCell<T>`. Nightly-only: `covariant_unsafe_cell`; const is nightly-only: `covariant_unsafe_cell`.

Returns a mutable reference to the underlying data.

This call borrows the `CovariantUnsafeCell` mutably (at compile-time) which guarantees that
we possess the only reference.

## Examples

```rust
#![feature(covariant_unsafe_cell)]
use std::cell::CovariantUnsafeCell;

let mut c = CovariantUnsafeCell::new(5);
*c.get_mut() += 1;

assert_eq!(*c.get_mut(), 6);
```

Source: [`covariant_unsafe_cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell/covariant_unsafe_cell.rs#L119).

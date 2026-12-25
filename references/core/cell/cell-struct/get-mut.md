# `Cell`: `get_mut`

```rust
pub const fn get_mut(&mut self) -> &mut T
```

`impl<T: ?Sized> Cell<T>`. Stable since 1.11.0; const since 1.88.0.

Returns a mutable reference to the underlying data.

This call borrows `Cell` mutably (at compile-time) which guarantees
that we possess the only reference.

However be cautious: this method expects `self` to be mutable, which is
generally not the case when using a `Cell`. If you require interior
mutability by reference, consider using `RefCell` which provides
run-time checked mutable borrows through its [`borrow_mut`](../ref-cell-struct/borrow-mut-and-try-borrow-mut.md#borrow_mut) method.

## Examples

```rust
use std::cell::Cell;

let mut c = Cell::new(5);
*c.get_mut() += 1;

assert_eq!(c.get(), 6);
```

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L632).

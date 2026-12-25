# `RefCell`: `get_mut`

```rust
pub fn get_mut(&mut self) -> &mut T
```

`impl<T: ?Sized> RefCell<T>`. Stable since 1.11.0; const is nightly-only: `const_ref_cell`.

Returns a mutable reference to the underlying data.

Since this method borrows `RefCell` mutably, it is statically guaranteed
that no borrows to the underlying data exist. The dynamic checks inherent
in [`borrow_mut`](borrow-mut-and-try-borrow-mut.md#borrow_mut) and most other methods of `RefCell` are therefore
unnecessary. Note that this method does not reset the borrowing state if borrows were previously leaked
(e.g., via [`forget()`](../../mem/forget-and-forget-unsized.md) on a [`Ref`](../ref-struct/ref-struct.md) or [`RefMut`](../ref-mut-struct/ref-mut-struct.md)). For that purpose,
consider using the unstable [`undo_leak`](undo-leak.md) method.

This method can only be called if `RefCell` can be mutably borrowed,
which in general is only the case directly after the `RefCell` has
been created. In these situations, skipping the aforementioned dynamic
borrowing checks may yield better ergonomics and runtime-performance.

In most situations where `RefCell` is used, it can't be borrowed mutably.
Use [`borrow_mut`](borrow-mut-and-try-borrow-mut.md#borrow_mut) to get mutable access to the underlying data then.

## Examples

```rust
use std::cell::RefCell;

let mut c = RefCell::new(5);
*c.get_mut() += 1;

assert_eq!(c, RefCell::new(6));
```

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L1333).

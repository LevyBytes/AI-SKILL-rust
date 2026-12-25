# `RefCell`: `undo_leak`

```rust
pub const fn undo_leak(&mut self) -> &mut T
```

`impl<T: ?Sized> RefCell<T>`. Nightly-only: `cell_leak`; const is nightly-only: `const_ref_cell`.

Undo the effect of leaked guards on the borrow state of the `RefCell`.

This call is similar to [`get_mut`](get-mut.md) but more specialized. It borrows `RefCell` mutably to
ensure no borrows exist and then resets the state tracking shared borrows. This is relevant
if some `Ref` or `RefMut` borrows have been leaked.

## Examples

```rust
#![feature(cell_leak)]
use std::cell::RefCell;

let mut c = RefCell::new(0);
std::mem::forget(c.borrow_mut());

assert!(c.try_borrow().is_err());
c.undo_leak();
assert!(c.try_borrow().is_ok());
```

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L1360).

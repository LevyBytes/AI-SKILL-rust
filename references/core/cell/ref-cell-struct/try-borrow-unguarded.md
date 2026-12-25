# `RefCell`: `try_borrow_unguarded`

```rust
pub unsafe fn try_borrow_unguarded(&self) -> Result<&T, BorrowError>
```

`impl<T: ?Sized> RefCell<T>`. Stable since 1.37.0; const is nightly-only: `const_ref_cell`.

Immutably borrows the wrapped value, returning an error if the value is
currently mutably borrowed.

## Safety

Unlike `RefCell::borrow`, this method is unsafe because it does not
return a `Ref`, thus leaving the borrow flag untouched. Mutably
borrowing the `RefCell` while the reference returned by this method
is alive is undefined behavior.

## Examples

```rust
use std::cell::RefCell;

let c = RefCell::new(5);

{
    let m = c.borrow_mut();
    assert!(unsafe { c.try_borrow_unguarded() }.is_err());
}

{
    let m = c.borrow();
    assert!(unsafe { c.try_borrow_unguarded() }.is_ok());
}
```

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L1395).

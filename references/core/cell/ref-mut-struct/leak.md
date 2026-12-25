# `RefMut`: `leak`

```rust
pub const fn leak(orig: RefMut<'b, T>) -> &'b mut T
```

`impl<'b, T: ?Sized> RefMut<'b, T>`. Nightly-only: `cell_leak`; const is nightly-only: `const_ref_cell`.

Converts into a mutable reference to the underlying data.

The underlying `RefCell` can not be borrowed from again and will always appear already
mutably borrowed, making the returned reference the only to the interior.

This is an associated function that needs to be used as
`RefMut::leak(...)`. A method would interfere with methods of the
same name on the contents of a `RefCell` used through `Deref`.

## Examples

```rust
#![feature(cell_leak)]
use std::cell::{RefCell, RefMut};
let cell = RefCell::new(0);

let value = RefMut::leak(cell.borrow_mut());
assert_eq!(*value, 0);
*value = 1;

assert!(cell.try_borrow_mut().is_err());
```

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L2036).

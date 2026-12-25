# `Ref`: `leak`

```rust
pub const fn leak(orig: Ref<'b, T>) -> &'b T
```

`impl<'b, T: ?Sized> Ref<'b, T>`. Nightly-only: `cell_leak`; const is nightly-only: `const_ref_cell`.

Converts into a reference to the underlying data.

The underlying `RefCell` can never be mutably borrowed from again and will always appear
already immutably borrowed. It is not a good idea to leak more than a constant number of
references. The `RefCell` can be immutably borrowed again if only a smaller number of leaks
have occurred in total.

This is an associated function that needs to be used as
`Ref::leak(...)`. A method would interfere with methods of the
same name on the contents of a `RefCell` used through `Deref`.

## Examples

```rust
#![feature(cell_leak)]
use std::cell::{RefCell, Ref};
let cell = RefCell::new(0);

let value = Ref::leak(cell.borrow());
assert_eq!(*value, 0);

assert!(cell.try_borrow().is_ok());
assert!(cell.try_borrow_mut().is_err());
```

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L1817).

# `Cell`: `get_cloned` and the `CloneFromCell` trait

## `get_cloned`

```rust
pub fn get_cloned(&self) -> Self
```

`impl<T: CloneFromCell> Cell<T>`. Nightly-only: `cell_get_cloned`.

Get a clone of the `Cell` that contains a copy of the original value.

This allows a cheaply `Clone`-able type like an `Rc` to be stored in a `Cell`, exposing the
cheaper `clone()` method.

### Examples

```rust
#![feature(cell_get_cloned)]

use core::cell::Cell;
use std::rc::Rc;

let rc = Rc::new(1usize);
let c1 = Cell::new(rc);
let c2 = c1.get_cloned();
assert_eq!(*c2.into_inner(), 1);
```

## `CloneFromCell` trait

```rust
pub unsafe trait CloneFromCell: Clone
```

`std::cell::CloneFromCell`, also `core::cell::CloneFromCell`. Nightly-only: `cell_get_cloned`.

Types for which cloning `Cell<Self>` is sound.

### Safety

Implementing this trait for a type is sound if and only if the following code is sound for T =
that type.

```rust
#![feature(cell_get_cloned)]
# use std::cell::{CloneFromCell, Cell};
fn clone_from_cell<T: CloneFromCell>(cell: &Cell<T>) -> T {
    unsafe { T::clone(&*cell.as_ptr()) }
}
```

Importantly, you can't just implement `CloneFromCell` for any arbitrary `Copy` type, e.g. the
following is unsound:

```rust
# use std::cell::Cell;

#[derive(Copy, Debug)]
pub struct Bad<'a>(Option<&'a Cell<Bad<'a>>>, u8);

impl Clone for Bad<'_> {
    fn clone(&self) -> Self {
        let a: &u8 = &self.1;
        // when self.0 points to self, we write to self.1 while we have a live `&u8` pointing to
        // it -- this is UB
        self.0.unwrap().set(Self(None, 1));
        dbg!((a, self));
        Self(None, 0)
    }
}

// this is not sound
// unsafe impl CloneFromCell for Bad<'_> {}
```

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L841).

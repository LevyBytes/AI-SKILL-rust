# `RefMut`: `map`

```rust
pub fn map<U: ?Sized, F>(orig: RefMut<'b, T>, f: F) -> RefMut<'b, U>
where
    F: FnOnce(&mut T) -> &mut U,
```

`impl<'b, T: ?Sized> RefMut<'b, T>`. Stable since 1.8.0.

Makes a new `RefMut` for a component of the borrowed data, e.g., an enum
variant.

The `RefCell` is already mutably borrowed, so this cannot fail.

This is an associated function that needs to be used as
`RefMut::map(...)`. A method would interfere with methods of the same
name on the contents of a `RefCell` used through `Deref`.

## Examples

```rust
use std::cell::{RefCell, RefMut};

let c = RefCell::new((5, 'b'));
{
    let b1: RefMut<'_, (u32, char)> = c.borrow_mut();
    let mut b2: RefMut<'_, u32> = RefMut::map(b1, |t| &mut t.0);
    assert_eq!(*b2, 5);
    *b2 = 42;
}
assert_eq!(*c.borrow(), (42, 'b'));
```

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L1864).

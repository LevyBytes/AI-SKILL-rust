# `RefMut`: `map_split`

```rust
pub fn map_split<U: ?Sized, V: ?Sized, F>(
    orig: RefMut<'b, T>,
    f: F,
) -> (RefMut<'b, U>, RefMut<'b, V>)
where
    F: FnOnce(&mut T) -> (&mut U, &mut V),
```

`impl<'b, T: ?Sized> RefMut<'b, T>`. Stable since 1.35.0.

Splits a `RefMut` into multiple `RefMut`s for different components of the
borrowed data.

The underlying `RefCell` will remain mutably borrowed until both
returned `RefMut`s go out of scope.

The `RefCell` is already mutably borrowed, so this cannot fail.

This is an associated function that needs to be used as
`RefMut::map_split(...)`. A method would interfere with methods of the
same name on the contents of a `RefCell` used through `Deref`.

## Examples

```rust
use std::cell::{RefCell, RefMut};

let cell = RefCell::new([1, 2, 3, 4]);
let borrow = cell.borrow_mut();
let (mut begin, mut end) = RefMut::map_split(borrow, |slice| slice.split_at_mut(2));
assert_eq!(*begin, [1, 2]);
assert_eq!(*end, [3, 4]);
begin.copy_from_slice(&[4, 3]);
end.copy_from_slice(&[2, 1]);
```

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L1997).

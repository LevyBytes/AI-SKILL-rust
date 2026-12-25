# `RefMut`: `filter_map` and `try_map`

## `filter_map`

```rust
pub fn filter_map<U: ?Sized, F>(orig: RefMut<'b, T>, f: F) -> Result<RefMut<'b, U>, Self>
where
    F: FnOnce(&mut T) -> Option<&mut U>,
```

`impl<'b, T: ?Sized> RefMut<'b, T>`. Stable since 1.63.0.

Makes a new `RefMut` for an optional component of the borrowed data. The
original guard is returned as an `Err(..)` if the closure returns
`None`.

The `RefCell` is already mutably borrowed, so this cannot fail.

This is an associated function that needs to be used as
`RefMut::filter_map(...)`. A method would interfere with methods of the
same name on the contents of a `RefCell` used through `Deref`.

### Examples

```rust
use std::cell::{RefCell, RefMut};

let c = RefCell::new(vec![1, 2, 3]);

{
    let b1: RefMut<'_, Vec<u32>> = c.borrow_mut();
    let mut b2: Result<RefMut<'_, u32>, _> = RefMut::filter_map(b1, |v| v.get_mut(1));

    if let Ok(mut b2) = b2 {
        *b2 += 2;
    }
}

assert_eq!(*c.borrow(), vec![1, 4, 3]);
```

## `try_map`

```rust
pub fn try_map<U: ?Sized, E>(
    orig: RefMut<'b, T>,
    f: impl FnOnce(&mut T) -> Result<&mut U, E>,
) -> Result<RefMut<'b, U>, (Self, E)>
```

`impl<'b, T: ?Sized> RefMut<'b, T>`. Nightly-only: `refcell_try_map`.

Tries to makes a new `RefMut` for a component of the borrowed data.
On failure, the original guard is returned alongside with the error
returned by the closure.

The `RefCell` is already mutably borrowed, so this cannot fail.

This is an associated function that needs to be used as
`RefMut::try_map(...)`. A method would interfere with methods of the same
name on the contents of a `RefCell` used through `Deref`.

### Examples

```rust
#![feature(refcell_try_map)]
use std::cell::{RefCell, RefMut};
use std::str::{from_utf8_mut, Utf8Error};

let c = RefCell::new(vec![0x68, 0x65, 0x6C, 0x6C, 0x6F]);
{
    let b1: RefMut<'_, Vec<u8>> = c.borrow_mut();
    let b2: Result<RefMut<'_, str>, _> = RefMut::try_map(b1, |v| from_utf8_mut(v));
    let mut b2 = b2.unwrap();
    assert_eq!(&*b2, "hello");
    b2.make_ascii_uppercase();
}
assert_eq!(*c.borrow(), "HELLO".as_bytes());

let c = RefCell::new(vec![0xFF]);
let b1: RefMut<'_, Vec<u8>> = c.borrow_mut();
let b2: Result<_, (RefMut<'_, Vec<u8>>, Utf8Error)> = RefMut::try_map(b1, |v| from_utf8_mut(v));
let (b3, e) = b2.unwrap_err();
assert_eq!(*b3, vec![0xFF]);
assert_eq!(e.valid_up_to(), 0);
```

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L1902).

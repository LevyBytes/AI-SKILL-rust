# `Ref`: `filter_map` and `try_map`

## `filter_map`

```rust
pub fn filter_map<U: ?Sized, F>(orig: Ref<'b, T>, f: F) -> Result<Ref<'b, U>, Self>
where
    F: FnOnce(&T) -> Option<&U>,
```

`impl<'b, T: ?Sized> Ref<'b, T>`. Stable since 1.63.0.

Makes a new `Ref` for an optional component of the borrowed data. The
original guard is returned as an `Err(..)` if the closure returns
`None`.

The `RefCell` is already immutably borrowed, so this cannot fail.

This is an associated function that needs to be used as
`Ref::filter_map(...)`. A method would interfere with methods of the same
name on the contents of a `RefCell` used through `Deref`.

### Examples

```rust
use std::cell::{RefCell, Ref};

let c = RefCell::new(vec![1, 2, 3]);
let b1: Ref<'_, Vec<u32>> = c.borrow();
let b2: Result<Ref<'_, u32>, _> = Ref::filter_map(b1, |v| v.get(1));
assert_eq!(*b2.unwrap(), 2);
```

## `try_map`

```rust
pub fn try_map<U: ?Sized, E>(
    orig: Ref<'b, T>,
    f: impl FnOnce(&T) -> Result<&U, E>,
) -> Result<Ref<'b, U>, (Self, E)>
```

`impl<'b, T: ?Sized> Ref<'b, T>`. Nightly-only: `refcell_try_map`.

Tries to makes a new `Ref` for a component of the borrowed data.
On failure, the original guard is returned alongside with the error
returned by the closure.

The `RefCell` is already immutably borrowed, so this cannot fail.

This is an associated function that needs to be used as
`Ref::try_map(...)`. A method would interfere with methods of the same
name on the contents of a `RefCell` used through `Deref`.

### Examples

```rust
#![feature(refcell_try_map)]
use std::cell::{RefCell, Ref};
use std::str::{from_utf8, Utf8Error};

let c = RefCell::new(vec![0xF0, 0x9F, 0xA6 ,0x80]);
let b1: Ref<'_, Vec<u8>> = c.borrow();
let b2: Result<Ref<'_, str>, _> = Ref::try_map(b1, |v| from_utf8(v));
assert_eq!(&*b2.unwrap(), "🦀");

let c = RefCell::new(vec![0xF0, 0x9F, 0xA6]);
let b1: Ref<'_, Vec<u8>> = c.borrow();
let b2: Result<_, (Ref<'_, Vec<u8>>, Utf8Error)> = Ref::try_map(b1, |v| from_utf8(v));
let (b3, e) = b2.unwrap_err();
assert_eq!(*b3, vec![0xF0, 0x9F, 0xA6]);
assert_eq!(e.valid_up_to(), 0);
```

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L1706).

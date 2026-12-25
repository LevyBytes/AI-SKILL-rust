# `Rc`: `into_array`

```rust
pub fn into_array<const N: usize>(self) -> Result<Rc<[T; N], A>, Self>
```

`impl<T, A: Allocator> Rc<[T], A>`. Nightly-only: `alloc_slice_into_array`.

Converts the reference-counted slice into a reference-counted array.

This operation does not reallocate; the underlying array of the slice is simply reinterpreted as an array type.

## Errors

Returns the original `Rc<[T]>` in the `Err` variant if `self.len()` does not equal `N`.

## Examples

```rust
#![feature(alloc_slice_into_array)]
use std::rc::Rc;

let rc_slice: Rc<[i32]> = Rc::new([1, 2, 3]);

let rc_array: Rc<[i32; 3]> = rc_slice.into_array().unwrap();
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L1291).

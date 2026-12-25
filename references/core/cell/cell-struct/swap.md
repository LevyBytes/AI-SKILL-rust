# `Cell`: `swap`

```rust
pub fn swap(&self, other: &Self)
```

`impl<T> Cell<T>`. Stable since 1.17.0.

Swaps the values of two `Cell`s.

The difference with `std::mem::swap` is that this function doesn't
require a `&mut` reference.

## Panics

This function will panic if `self` and `other` are different `Cell`s that partially overlap.
(Using just standard library methods, it is impossible to create such partially overlapping `Cell`s.
However, unsafe code is allowed to e.g. create two `&Cell<[i32; 2]>` that partially overlap.)

## Examples

```rust
use std::cell::Cell;

let c1 = Cell::new(5i32);
let c2 = Cell::new(10i32);
c1.swap(&c2);
assert_eq!(10, c1.get());
assert_eq!(5, c2.get());
```

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L468).

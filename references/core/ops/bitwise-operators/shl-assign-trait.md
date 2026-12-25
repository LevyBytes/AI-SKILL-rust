# `std::ops::ShlAssign` trait

```rust
pub trait ShlAssign<Rhs = Self>
```

`std::ops::ShlAssign`, also `core::ops::ShlAssign`. Stable since 1.8.0; const is nightly-only: `const_ops`.

The left shift assignment operator `<<=`.

## Examples

An implementation of `ShlAssign` for a wrapper around `usize`.

```rust
use std::ops::ShlAssign;

#[derive(Debug, PartialEq)]
struct Scalar(usize);

impl ShlAssign<usize> for Scalar {
    fn shl_assign(&mut self, rhs: usize) {
        self.0 <<= rhs;
    }
}

let mut scalar = Scalar(4);
scalar <<= 2;
assert_eq!(scalar, Scalar(16));
```

## `shl_assign`

```rust
fn shl_assign(&mut self, rhs: Rhs)
```

Required. Stable since 1.8.0; const is nightly-only: `const_ops`.

Performs the `<<=` operation.

### Examples

```rust
let mut x: u8 = 5;
x <<= 1;
assert_eq!(x, 10);

let mut x: u8 = 1;
x <<= 1;
assert_eq!(x, 2);
```

Source: [`bit.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/bit.rs#L939).

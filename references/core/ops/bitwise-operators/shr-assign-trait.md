# `std::ops::ShrAssign` trait

```rust
pub trait ShrAssign<Rhs = Self>
```

`std::ops::ShrAssign`, also `core::ops::ShrAssign`. Stable since 1.8.0; const is nightly-only: `const_ops`.

The right shift assignment operator `>>=`.

## Examples

An implementation of `ShrAssign` for a wrapper around `usize`.

```rust
use std::ops::ShrAssign;

#[derive(Debug, PartialEq)]
struct Scalar(usize);

impl ShrAssign<usize> for Scalar {
    fn shr_assign(&mut self, rhs: usize) {
        self.0 >>= rhs;
    }
}

let mut scalar = Scalar(16);
scalar >>= 2;
assert_eq!(scalar, Scalar(4));
```

## `shr_assign`

```rust
fn shr_assign(&mut self, rhs: Rhs)
```

Required. Stable since 1.8.0; const is nightly-only: `const_ops`.

Performs the `>>=` operation.

### Examples

```rust
let mut x: u8 = 5;
x >>= 1;
assert_eq!(x, 2);

let mut x: u8 = 2;
x >>= 1;
assert_eq!(x, 1);
```

Source: [`bit.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/bit.rs#L1026).

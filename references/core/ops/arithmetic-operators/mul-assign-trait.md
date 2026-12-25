# `std::ops::MulAssign` trait

```rust
pub trait MulAssign<Rhs = Self>
```

`std::ops::MulAssign`, also `core::ops::MulAssign`. Stable since 1.8.0; const is nightly-only: `const_ops`.

The multiplication assignment operator `*=`.

## Examples

```rust
use std::ops::MulAssign;

#[derive(Debug, PartialEq)]
struct Frequency { hertz: f64 }

impl MulAssign<f64> for Frequency {
    fn mul_assign(&mut self, rhs: f64) {
        self.hertz *= rhs;
    }
}

let mut frequency = Frequency { hertz: 50.0 };
frequency *= 4.0;
assert_eq!(Frequency { hertz: 200.0 }, frequency);
```

## `mul_assign`

```rust
fn mul_assign(&mut self, rhs: Rhs)
```

Required. Stable since 1.8.0; const is nightly-only: `const_ops`.

Performs the `*=` operation.

### Example

```rust
let mut x: u32 = 12;
x *= 2;
assert_eq!(x, 24);
```

Source: [`arith.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/arith.rs#L901).

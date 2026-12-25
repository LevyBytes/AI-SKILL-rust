# `std::ops::DivAssign` trait

```rust
pub trait DivAssign<Rhs = Self>
```

`std::ops::DivAssign`, also `core::ops::DivAssign`. Stable since 1.8.0; const is nightly-only: `const_ops`.

The division assignment operator `/=`.

## Examples

```rust
use std::ops::DivAssign;

#[derive(Debug, PartialEq)]
struct Frequency { hertz: f64 }

impl DivAssign<f64> for Frequency {
    fn div_assign(&mut self, rhs: f64) {
        self.hertz /= rhs;
    }
}

let mut frequency = Frequency { hertz: 200.0 };
frequency /= 4.0;
assert_eq!(Frequency { hertz: 50.0 }, frequency);
```

## `div_assign`

```rust
fn div_assign(&mut self, rhs: Rhs)
```

Required. Stable since 1.8.0; const is nightly-only: `const_ops`.

Performs the `/=` operation.

### Example

```rust
let mut x: u32 = 12;
x /= 2;
assert_eq!(x, 6);
```

Source: [`arith.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/arith.rs#L963).

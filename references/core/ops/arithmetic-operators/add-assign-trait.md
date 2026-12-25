# `std::ops::AddAssign` trait

```rust
pub trait AddAssign<Rhs = Self>
```

`std::ops::AddAssign`, also `core::ops::AddAssign`. Stable since 1.8.0; const is nightly-only: `const_ops`.

The addition assignment operator `+=`.

## Examples

This example creates a `Point` struct that implements the `AddAssign`
trait, and then demonstrates add-assigning to a mutable `Point`.

```rust
use std::ops::AddAssign;

#[derive(Debug, Copy, Clone, PartialEq)]
struct Point {
    x: i32,
    y: i32,
}

impl AddAssign for Point {
    fn add_assign(&mut self, other: Self) {
        *self = Self {
            x: self.x + other.x,
            y: self.y + other.y,
        };
    }
}

let mut point = Point { x: 1, y: 0 };
point += Point { x: 2, y: 3 };
assert_eq!(point, Point { x: 3, y: 3 });
```

## `add_assign`

```rust
fn add_assign(&mut self, rhs: Rhs)
```

Required. Stable since 1.8.0; const is nightly-only: `const_ops`.

Performs the `+=` operation.

### Example

```rust
let mut x: u32 = 12;
x += 1;
assert_eq!(x, 13);
```

Source: [`arith.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/arith.rs#L768).

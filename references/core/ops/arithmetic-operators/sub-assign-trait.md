# `std::ops::SubAssign` trait

```rust
pub trait SubAssign<Rhs = Self>
```

`std::ops::SubAssign`, also `core::ops::SubAssign`. Stable since 1.8.0; const is nightly-only: `const_ops`.

The subtraction assignment operator `-=`.

## Examples

This example creates a `Point` struct that implements the `SubAssign`
trait, and then demonstrates sub-assigning to a mutable `Point`.

```rust
use std::ops::SubAssign;

#[derive(Debug, Copy, Clone, PartialEq)]
struct Point {
    x: i32,
    y: i32,
}

impl SubAssign for Point {
    fn sub_assign(&mut self, other: Self) {
        *self = Self {
            x: self.x - other.x,
            y: self.y - other.y,
        };
    }
}

let mut point = Point { x: 3, y: 3 };
point -= Point { x: 2, y: 3 };
assert_eq!(point, Point {x: 1, y: 0});
```

## `sub_assign`

```rust
fn sub_assign(&mut self, rhs: Rhs)
```

Required. Stable since 1.8.0; const is nightly-only: `const_ops`.

Performs the `-=` operation.

### Example

```rust
let mut x: u32 = 12;
x -= 1;
assert_eq!(x, 11);
```

Source: [`arith.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/arith.rs#L839).

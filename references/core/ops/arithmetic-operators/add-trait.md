# `std::ops::Add` trait

`std::ops::Add`, also `core::ops::Add`.

```rust
pub trait Add<Rhs = Self>
```

Stable since 1.0.0; const is nightly-only: `const_ops`.

The addition operator `+`.

Note that `Rhs` is `Self` by default, but this is not mandatory. For
example, [`std::time::SystemTime`](../../../std/time/system-time-struct/system-time-struct.md) implements `Add<Duration>`, which permits
operations of the form `SystemTime = SystemTime + Duration`.

## Examples

### `Add`able points

```rust
use std::ops::Add;

#[derive(Debug, Copy, Clone, PartialEq)]
struct Point {
    x: i32,
    y: i32,
}

impl Add for Point {
    type Output = Self;

    fn add(self, other: Self) -> Self {
        Self {
            x: self.x + other.x,
            y: self.y + other.y,
        }
    }
}

assert_eq!(Point { x: 1, y: 0 } + Point { x: 2, y: 3 },
           Point { x: 3, y: 3 });
```

### Implementing `Add` with generics

Here is an example of the same `Point` struct implementing the `Add` trait
using generics.

```rust
use std::ops::Add;

#[derive(Debug, Copy, Clone, PartialEq)]
struct Point<T> {
    x: T,
    y: T,
}

// Notice that the implementation uses the associated type `Output`.
impl<T: Add<Output = T>> Add for Point<T> {
    type Output = Self;

    fn add(self, other: Self) -> Self::Output {
        Self {
            x: self.x + other.x,
            y: self.y + other.y,
        }
    }
}

assert_eq!(Point { x: 1, y: 0 } + Point { x: 2, y: 3 },
           Point { x: 3, y: 3 });
```

Source: [`arith.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/arith.rs#L76).

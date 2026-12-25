# `std::ops`: overloading `+` and `-` for a `Point` struct

## Examples

This example creates a `Point` struct that implements [`Add`](arithmetic-operators/add-trait.md) and [`Sub`](arithmetic-operators/sub-trait.md),
and then demonstrates adding and subtracting two `Point`s.

```rust
use std::ops::{Add, Sub};

#[derive(Debug, Copy, Clone, PartialEq)]
struct Point {
    x: i32,
    y: i32,
}

impl Add for Point {
    type Output = Self;

    fn add(self, other: Self) -> Self {
        Self {x: self.x + other.x, y: self.y + other.y}
    }
}

impl Sub for Point {
    type Output = Self;

    fn sub(self, other: Self) -> Self {
        Self {x: self.x - other.x, y: self.y - other.y}
    }
}

assert_eq!(Point {x: 3, y: 3}, Point {x: 1, y: 0} + Point {x: 2, y: 3});
assert_eq!(Point {x: -1, y: -3}, Point {x: 1, y: 0} - Point {x: 2, y: 3});
```

See the documentation for each trait for an example implementation.

The [`Fn`](closure-traits/fn-trait.md), [`FnMut`](closure-traits/fn-mut-trait.md), and [`FnOnce`](closure-traits/fn-once-trait.md) traits are implemented by types that can be
invoked like functions. Note that [`Fn`](closure-traits/fn-trait.md) takes `&self`, [`FnMut`](closure-traits/fn-mut-trait.md) takes `&mut self` and [`FnOnce`](closure-traits/fn-once-trait.md) takes `self`. These correspond to the three kinds of
methods that can be invoked on an instance: call-by-reference,
call-by-mutable-reference, and call-by-value. The most common use of these
traits is to act as bounds to higher-level functions that take functions or
closures as arguments.

Taking a [`Fn`](closure-traits/fn-trait.md) as a parameter:

```rust
fn call_with_one<F>(func: F) -> usize
    where F: Fn(usize) -> usize
{
    func(1)
}

let double = |x| x * 2;
assert_eq!(call_with_one(double), 2);
```

Source: [`ops`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/mod.rs).

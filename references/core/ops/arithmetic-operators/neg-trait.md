# `std::ops::Neg` trait

```rust
pub trait Neg
```

`std::ops::Neg`, also `core::ops::Neg`. Stable since 1.0.0; const is nightly-only: `const_ops`.

The unary negation operator `-`.

## Examples

An implementation of `Neg` for `Sign`, which allows the use of `-` to
negate its value.

```rust
use std::ops::Neg;

#[derive(Debug, PartialEq)]
enum Sign {
    Negative,
    Zero,
    Positive,
}

impl Neg for Sign {
    type Output = Self;

    fn neg(self) -> Self::Output {
        match self {
            Sign::Negative => Sign::Positive,
            Sign::Zero => Sign::Zero,
            Sign::Positive => Sign::Negative,
        }
    }
}

// A negative positive is a negative.
assert_eq!(-Sign::Positive, Sign::Negative);
// A double negative is a positive.
assert_eq!(-Sign::Negative, Sign::Positive);
// Zero is its own negation.
assert_eq!(-Sign::Zero, Sign::Zero);
```

## `Output`

```rust
type Output
```

Required. Stable since 1.0.0; const is nightly-only: `const_ops`.

The resulting type after applying the `-` operator.

## `neg`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
fn neg(self) -> Self::Output
```

Required. Stable since 1.0.0; const is nightly-only: `const_ops`.

Performs the unary `-` operation.

### Example

```rust
let x: i32 = 12;
assert_eq!(-x, -12);
```

Source: [`arith.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/arith.rs#L690).

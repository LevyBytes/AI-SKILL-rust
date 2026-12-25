# `std::ops::Not` trait

```rust
pub trait Not
```

`std::ops::Not`, also `core::ops::Not`. Stable since 1.0.0; const is nightly-only: `const_ops`.

The unary logical negation operator `!`.

## Examples

An implementation of `Not` for `Answer`, which enables the use of `!` to
invert its value.

```rust
use std::ops::Not;

#[derive(Debug, PartialEq)]
enum Answer {
    Yes,
    No,
}

impl Not for Answer {
    type Output = Self;

    fn not(self) -> Self::Output {
        match self {
            Answer::Yes => Answer::No,
            Answer::No => Answer::Yes
        }
    }
}

assert_eq!(!Answer::Yes, Answer::No);
assert_eq!(!Answer::No, Answer::Yes);
```

## `Output`

```rust
type Output
```

Required. Stable since 1.0.0; const is nightly-only: `const_ops`.

The resulting type after applying the `!` operator.

## `not`

```rust
#[must_use]
fn not(self) -> Self::Output
```

Required. Stable since 1.0.0; const is nightly-only: `const_ops`.

Performs the unary `!` operation.

### Examples

```rust
assert_eq!(!true, false);
assert_eq!(!false, true);
assert_eq!(!1u8, 254);
assert_eq!(!0u8, 255);
```

Source: [`bit.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/bit.rs#L35).

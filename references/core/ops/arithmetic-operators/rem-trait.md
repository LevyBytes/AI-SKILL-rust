# `std::ops::Rem` trait

```rust
pub trait Rem<Rhs = Self>
```

`std::ops::Rem`, also `core::ops::Rem`. Stable since 1.0.0; const is nightly-only: `const_ops`.

The remainder operator `%`.

Note that `Rhs` is `Self` by default, but this is not mandatory.

## Examples

This example implements `Rem` on a `SplitSlice` object. After `Rem` is
implemented, one can use the `%` operator to find out what the remaining
elements of the slice would be after splitting it into equal slices of a
given length.

```rust
use std::ops::Rem;

#[derive(PartialEq, Debug)]
struct SplitSlice<'a, T> {
    slice: &'a [T],
}

impl<'a, T> Rem<usize> for SplitSlice<'a, T> {
    type Output = Self;

    fn rem(self, modulus: usize) -> Self::Output {
        let len = self.slice.len();
        let rem = len % modulus;
        let start = len - rem;
        Self {slice: &self.slice[start..]}
    }
}

// If we were to divide &[0, 1, 2, 3, 4, 5, 6, 7] into slices of size 3,
// the remainder would be &[6, 7].
assert_eq!(SplitSlice { slice: &[0, 1, 2, 3, 4, 5, 6, 7] } % 3,
           SplitSlice { slice: &[6, 7] });
```

## `Output`

```rust
type Output
```

Required. Stable since 1.0.0; const is nightly-only: `const_ops`.

The resulting type after applying the `%` operator.

## `rem`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
fn rem(self, rhs: Rhs) -> Self::Output
```

Required. Stable since 1.0.0; const is nightly-only: `const_ops`.

Performs the `%` operation.

### Example

```rust
assert_eq!(12 % 10, 2);
```

Source: [`arith.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/arith.rs#L569).

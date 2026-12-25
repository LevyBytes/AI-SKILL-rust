# `std::ops::Mul` trait

```rust
pub trait Mul<Rhs = Self>
```

`std::ops::Mul`, also `core::ops::Mul`. Stable since 1.0.0; const is nightly-only: `const_ops`.

The multiplication operator `*`.

Note that `Rhs` is `Self` by default, but this is not mandatory.

## Examples

### `Mul`tipliable rational numbers

The full example is in [mul-trait-example.rs](../../../../assets/core/mul-trait-example.rs), 54 lines.

### Multiplying vectors by scalars as in linear algebra

```rust
use std::ops::Mul;

struct Scalar { value: usize }

#[derive(Debug, PartialEq)]
struct Vector { value: Vec<usize> }

impl Mul<Scalar> for Vector {
    type Output = Self;

    fn mul(self, rhs: Scalar) -> Self::Output {
        Self { value: self.value.iter().map(|v| v * rhs.value).collect() }
    }
}

let vector = Vector { value: vec![2, 4, 6] };
let scalar = Scalar { value: 3 };
assert_eq!(vector * scalar, Vector { value: vec![6, 12, 18] });
```

## `Output`

```rust
type Output
```

Required. Stable since 1.0.0; const is nightly-only: `const_ops`.

The resulting type after applying the `*` operator.

## `mul`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
fn mul(self, rhs: Rhs) -> Self::Output
```

Required. Stable since 1.0.0; const is nightly-only: `const_ops`.

Performs the `*` operation.

### Example

```rust
assert_eq!(12 * 2, 24);
```

Source: [`arith.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/arith.rs#L322).

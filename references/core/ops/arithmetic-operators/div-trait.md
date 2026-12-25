# `std::ops::Div` trait

```rust
pub trait Div<Rhs = Self>
```

`std::ops::Div`, also `core::ops::Div`. Stable since 1.0.0; const is nightly-only: `const_ops`.

The division operator `/`.

Note that `Rhs` is `Self` by default, but this is not mandatory.

## Examples

### `Div`idable rational numbers

The full example is in [div-trait-example.rs](../../../../assets/core/div-trait-example.rs), 58 lines.

### Dividing vectors by scalars as in linear algebra

```rust
use std::ops::Div;

struct Scalar { value: f32 }

#[derive(Debug, PartialEq)]
struct Vector { value: Vec<f32> }

impl Div<Scalar> for Vector {
    type Output = Self;

    fn div(self, rhs: Scalar) -> Self::Output {
        Self { value: self.value.iter().map(|v| v / rhs.value).collect() }
    }
}

let scalar = Scalar { value: 2f32 };
let vector = Vector { value: vec![2f32, 4f32, 6f32] };
assert_eq!(vector / scalar, Vector { value: vec![1f32, 2f32, 3f32] });
```

## `Output`

```rust
type Output
```

Required. Stable since 1.0.0; const is nightly-only: `const_ops`.

The resulting type after applying the `/` operator.

## `div`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
fn div(self, rhs: Rhs) -> Self::Output
```

Required. Stable since 1.0.0; const is nightly-only: `const_ops`.

Performs the `/` operation.

### Example

```rust
assert_eq!(12 / 2, 6);
```

Source: [`arith.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/arith.rs#L460).

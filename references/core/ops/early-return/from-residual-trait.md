# `std::ops::FromResidual` trait

```rust
pub trait FromResidual<R = <Self as Try>::Residual>
```

`std::ops::FromResidual`, also `core::ops::FromResidual`. Nightly-only: `try_trait_v2`; const is nightly-only: `const_try`.

Used to specify which residuals can be converted into which [`crate::ops::Try`](try-trait/try-trait.md) types.

Every `Try` type needs to be recreatable from its own associated
`Residual` type, but can also have additional `FromResidual` implementations
to support interconversion with other `Try` types.

## `from_residual`

```rust
fn from_residual(residual: R) -> Self
```

Required. Nightly-only: `try_trait_v2`; const is nightly-only: `const_try`.

Constructs the type from a compatible `Residual` type.

This should be implemented consistently with the `branch` method such
that applying the `?` operator will get back an equivalent residual:
`FromResidual::from_residual(r).branch() --> ControlFlow::Break(r)`.
(The residual is not mandated to be *identical* when interconversion is involved.)

### Examples

```rust
#![feature(try_trait_v2)]
use std::ops::{ControlFlow, FromResidual};

assert_eq!(Result::<String, i64>::from_residual(Err(3_u8)), Err(3));
assert_eq!(Option::<String>::from_residual(None), None);
assert_eq!(
    ControlFlow::<_, String>::from_residual(ControlFlow::Break(5)),
    ControlFlow::Break(5),
);
```

Source: [`try_trait.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/try_trait.rs#L310).

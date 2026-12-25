# `Try`: `branch` and `Residual`

## `branch`

```rust
fn branch(self) -> ControlFlow<Self::Residual, Self::Output>
```

Required. Nightly-only: `try_trait_v2`; const is nightly-only: `const_try`.

Used in `?` to decide whether the operator should produce a value
(because this returned [`ControlFlow::Continue`](../control-flow-enum/control-flow-enum.md))
or propagate a value back to the caller
(because this returned [`ControlFlow::Break`](../control-flow-enum/control-flow-enum.md)).

### Examples

```rust
#![feature(try_trait_v2)]
use std::ops::{ControlFlow, Try};

assert_eq!(Ok::<_, String>(3).branch(), ControlFlow::Continue(3));
assert_eq!(Err::<String, _>(3).branch(), ControlFlow::Break(Err(3)));

assert_eq!(Some(3).branch(), ControlFlow::Continue(3));
assert_eq!(None::<String>.branch(), ControlFlow::Break(None));

assert_eq!(ControlFlow::<String, _>::Continue(3).branch(), ControlFlow::Continue(3));
assert_eq!(
    ControlFlow::<_, String>::Break(3).branch(),
    ControlFlow::Break(ControlFlow::Break(3)),
);
```

## `Residual`

```rust
type Residual: Residual<Self::Output>
```

Required. Nightly-only: `try_trait_v2`; const is nightly-only: `const_try`.

The type of the value passed to [`FromResidual::from_residual`](../from-residual-trait.md#from_residual)
as part of `?` when short-circuiting.

This represents the possible values of the `Self` type which are *not*
represented by the `Output` type.

### Note to Implementors

The choice of this type is critical to interconversion.
Unlike the `Output` type, which will often be a raw generic type,
this type is typically a newtype of some sort to "color" the type
so that it's distinguishable from the residuals of other types.

This is why `Result<T, E>::Residual` is not `E`, but `Result<!, E>`.
That way it's distinct from `ControlFlow<E>::Residual`, for example,
and thus `?` on `ControlFlow` cannot be used in a method returning `Result`.

If you're making a generic type `Foo<T>` that implements `Try<Output = T>`,
then typically you can use `Foo<!>` as its `Residual`
type: that type will have a "hole" in the correct place, and will maintain the
"foo-ness" of the residual so other types need to opt-in to interconversion.

Source: [`try_trait.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/try_trait.rs#L219).

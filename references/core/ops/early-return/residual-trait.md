# `std::ops::Residual` trait

```rust
pub trait Residual<O>: Sized
```

`std::ops::Residual`, also `core::ops::Residual`. Nightly-only: `try_trait_v2_residual`; const is nightly-only: `const_try_residual`.

Allows retrieving the canonical type implementing [`Try`](try-trait/try-trait.md) that has this type
as its residual and allows it to hold an `O` as its output.

If you think of the `Try` trait as splitting a type into its [`Try::Output`](try-trait/output-and-from-output.md#output)
and [`Try::Residual`](try-trait/branch-and-residual.md#residual) components, this allows putting them back together.

For example,
`Result<T, E>: Try<Output = T, Residual = Result<!, E>>`,
and in the other direction,
`<Result<!, E> as Residual<T>>::TryType = Result<T, E>`.

## `TryType`

```rust
type TryType: Try<Output = O, Residual = Self>
```

Required. Nightly-only: `try_trait_v2_residual`; const is nightly-only: `const_try_residual`.

The "return" type of this meta-function.

Source: [`try_trait.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/try_trait.rs#L364).

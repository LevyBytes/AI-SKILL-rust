# Exponential intrinsics: `exp` and `exp2`

## `exp`

```rust
pub fn exp<T: Dispatch>(x: T) -> T
```

`std::intrinsics::exp`, also `core::intrinsics::exp`. Nightly-only: `core_intrinsics`.

Returns the exponential of a floating-point value.

The stabilized versions of this intrinsic are available on the float primitives via the
`exp` method. For example, [`f32::exp`](../../../std/primitive-types/float-types/exp-and-exp2.md#exp).

## `exp2`

```rust
pub fn exp2<T: Dispatch>(x: T) -> T
```

`std::intrinsics::exp2`, also `core::intrinsics::exp2`. Nightly-only: `core_intrinsics`.

Returns 2 raised to the power of a floating-point value.

The stabilized versions of this intrinsic are available on the float primitives via the
`exp2` method. For example, [`f32::exp2`](../../../std/primitive-types/float-types/exp-and-exp2.md#exp2).

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L1254).

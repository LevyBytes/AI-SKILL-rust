# Trigonometric intrinsics: `sin` and `cos`

## `sin`

```rust
pub fn sin<T: Dispatch>(x: T) -> T
```

`std::intrinsics::sin`, also `core::intrinsics::sin`. Nightly-only: `core_intrinsics`.

Returns the sine of a floating-point value.

The stabilized versions of this intrinsic are available on the float primitives via the
`sin` method. For example, [`f32::sin`](../../../std/primitive-types/float-types/sin-and-cos.md#sin).

## `cos`

```rust
pub fn cos<T: Dispatch>(x: T) -> T
```

`std::intrinsics::cos`, also `core::intrinsics::cos`. Nightly-only: `core_intrinsics`.

Returns the cosine of a floating-point value.

The stabilized versions of this intrinsic are available on the float primitives via the
`cos` method. For example, [`f32::cos`](../../../std/primitive-types/float-types/sin-and-cos.md#cos).

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L1168).

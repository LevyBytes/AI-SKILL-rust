# Logarithm intrinsics: `log`, `log2` and `log10`

## `log`

```rust
pub fn log<T: Dispatch>(x: T) -> T
```

`std::intrinsics::log`, also `core::intrinsics::log`. Nightly-only: `core_intrinsics`.

Returns the natural logarithm of a floating-point value.

The stabilized versions of this intrinsic are available on the float primitives via the
`ln` method. For example, [`f32::ln`](../../../std/primitive-types/float-types/ln.md).

## `log2`

```rust
pub fn log2<T: Dispatch>(x: T) -> T
```

`std::intrinsics::log2`, also `core::intrinsics::log2`. Nightly-only: `core_intrinsics`.

Returns the base 2 logarithm of a floating-point value.

The stabilized versions of this intrinsic are available on the float primitives via the
`log2` method. For example, [`f32::log2`](../../../std/primitive-types/float-types/log2.md#log2).

## `log10`

```rust
pub fn log10<T: Dispatch>(x: T) -> T
```

`std::intrinsics::log10`, also `core::intrinsics::log10`. Nightly-only: `core_intrinsics`.

Returns the base 10 logarithm of a floating-point value.

The stabilized versions of this intrinsic are available on the float primitives via the
`log10` method. For example, [`f32::log10`](../../../std/primitive-types/float-types/log10.md#log10).

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L1296).

# Algebraic float intrinsics: `fadd_algebraic`, `fsub_algebraic`, `fmul_algebraic`, `fdiv_algebraic` and `frem_algebraic`

## `fadd_algebraic`

```rust
pub const fn fadd_algebraic<T: FloatPrimitive>(a: T, b: T) -> T
```

`std::intrinsics::fadd_algebraic`, also `core::intrinsics::fadd_algebraic`. Nightly-only: `core_intrinsics`.

Float addition that allows optimizations based on algebraic rules.

Stabilized as [`f16::algebraic_add`](../../primitive-types/float-types/algebraic-add-to-algebraic-div.md#algebraic_add), [`f32::algebraic_add`](../../primitive-types/float-types/algebraic-add-to-algebraic-div.md#algebraic_add), [`f64::algebraic_add`](../../primitive-types/float-types/algebraic-add-to-algebraic-div.md#algebraic_add) and [`f128::algebraic_add`](../../primitive-types/float-types/algebraic-add-to-algebraic-div.md#algebraic_add).

## `fsub_algebraic`

```rust
pub const fn fsub_algebraic<T: FloatPrimitive>(a: T, b: T) -> T
```

`std::intrinsics::fsub_algebraic`, also `core::intrinsics::fsub_algebraic`. Nightly-only: `core_intrinsics`.

Float subtraction that allows optimizations based on algebraic rules.

Stabilized as [`f16::algebraic_sub`](../../primitive-types/float-types/algebraic-add-to-algebraic-div.md#algebraic_sub), [`f32::algebraic_sub`](../../primitive-types/float-types/algebraic-add-to-algebraic-div.md#algebraic_sub), [`f64::algebraic_sub`](../../primitive-types/float-types/algebraic-add-to-algebraic-div.md#algebraic_sub) and [`f128::algebraic_sub`](../../primitive-types/float-types/algebraic-add-to-algebraic-div.md#algebraic_sub).

## `fmul_algebraic`

```rust
pub const fn fmul_algebraic<T: FloatPrimitive>(a: T, b: T) -> T
```

`std::intrinsics::fmul_algebraic`, also `core::intrinsics::fmul_algebraic`. Nightly-only: `core_intrinsics`.

Float multiplication that allows optimizations based on algebraic rules.

Stabilized as [`f16::algebraic_mul`](../../primitive-types/float-types/algebraic-add-to-algebraic-div.md#algebraic_mul), [`f32::algebraic_mul`](../../primitive-types/float-types/algebraic-add-to-algebraic-div.md#algebraic_mul), [`f64::algebraic_mul`](../../primitive-types/float-types/algebraic-add-to-algebraic-div.md#algebraic_mul) and [`f128::algebraic_mul`](../../primitive-types/float-types/algebraic-add-to-algebraic-div.md#algebraic_mul).

## `fdiv_algebraic`

```rust
pub const fn fdiv_algebraic<T: FloatPrimitive>(a: T, b: T) -> T
```

`std::intrinsics::fdiv_algebraic`, also `core::intrinsics::fdiv_algebraic`. Nightly-only: `core_intrinsics`.

Float division that allows optimizations based on algebraic rules.

Stabilized as [`f16::algebraic_div`](../../primitive-types/float-types/algebraic-add-to-algebraic-div.md#algebraic_div), [`f32::algebraic_div`](../../primitive-types/float-types/algebraic-add-to-algebraic-div.md#algebraic_div), [`f64::algebraic_div`](../../primitive-types/float-types/algebraic-add-to-algebraic-div.md#algebraic_div) and [`f128::algebraic_div`](../../primitive-types/float-types/algebraic-add-to-algebraic-div.md#algebraic_div).

## `frem_algebraic`

```rust
pub const fn frem_algebraic<T: FloatPrimitive>(a: T, b: T) -> T
```

`std::intrinsics::frem_algebraic`, also `core::intrinsics::frem_algebraic`. Nightly-only: `core_intrinsics`.

Float remainder that allows optimizations based on algebraic rules.

Stabilized as [`f16::algebraic_rem`](../../primitive-types/float-types/algebraic-rem.md#algebraic_rem), [`f32::algebraic_rem`](../../primitive-types/float-types/algebraic-rem.md#algebraic_rem), [`f64::algebraic_rem`](../../primitive-types/float-types/algebraic-rem.md#algebraic_rem) and [`f128::algebraic_rem`](../../primitive-types/float-types/algebraic-rem.md#algebraic_rem).

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L1704).

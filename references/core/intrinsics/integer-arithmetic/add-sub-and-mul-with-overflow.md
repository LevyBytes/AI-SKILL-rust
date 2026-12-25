# Overflow-reporting intrinsics: `add_with_overflow`, `sub_with_overflow` and `mul_with_overflow`

## `add_with_overflow`

```rust
pub const fn add_with_overflow<T: Copy>(x: T, y: T) -> (T, bool)
```

`std::intrinsics::add_with_overflow`, also `core::intrinsics::add_with_overflow`. Nightly-only: `core_intrinsics`.

Performs checked integer addition.

[Safe to call, unlike most intrinsics](../abort-breakpoint-and-catch-unwind.md#abort).

The stabilized versions of this intrinsic are available on the integer
primitives via the `overflowing_add` method. For example,
[`u32::overflowing_add`](../../primitive-types/integer-types/arithmetic/checked-add-and-overflowing-add.md#overflowing_add)

## `sub_with_overflow`

```rust
pub const fn sub_with_overflow<T: Copy>(x: T, y: T) -> (T, bool)
```

`std::intrinsics::sub_with_overflow`, also `core::intrinsics::sub_with_overflow`. Nightly-only: `core_intrinsics`.

Performs checked integer subtraction

[Safe to call, unlike most intrinsics](../abort-breakpoint-and-catch-unwind.md#abort).

The stabilized versions of this intrinsic are available on the integer
primitives via the `overflowing_sub` method. For example,
[`u32::overflowing_sub`](../../primitive-types/integer-types/arithmetic/checked-sub-and-overflowing-sub.md#overflowing_sub)

## `mul_with_overflow`

```rust
pub const fn mul_with_overflow<T: Copy>(x: T, y: T) -> (T, bool)
```

`std::intrinsics::mul_with_overflow`, also `core::intrinsics::mul_with_overflow`. Nightly-only: `core_intrinsics`.

Performs checked integer multiplication

[Safe to call, unlike most intrinsics](../abort-breakpoint-and-catch-unwind.md#abort).

The stabilized versions of this intrinsic are available on the integer
primitives via the `overflowing_mul` method. For example,
[`u32::overflowing_mul`](../../primitive-types/integer-types/arithmetic/checked-mul-and-overflowing-mul.md#overflowing_mul)

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L1982).

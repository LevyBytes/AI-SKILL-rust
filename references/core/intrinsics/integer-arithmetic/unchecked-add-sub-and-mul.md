# Unchecked arithmetic: `unchecked_add`, `unchecked_sub` and `unchecked_mul`

## `unchecked_add`

```rust
pub const unsafe fn unchecked_add<T: Copy>(x: T, y: T) -> T
```

`std::intrinsics::unchecked_add`, also `core::intrinsics::unchecked_add`. Nightly-only: `core_intrinsics`.

Returns the result of an unchecked addition, resulting in
undefined behavior when `x + y > T::MAX` or `x + y < T::MIN`.

The stable counterpart of this intrinsic is `unchecked_add` on the various
integer types, such as [`u16::unchecked_add`](../../primitive-types/integer-types/arithmetic/strict-add-and-unchecked-add.md#unchecked_add) and [`i64::unchecked_add`](../../primitive-types/integer-types/arithmetic/strict-add-and-unchecked-add.md#unchecked_add).

## `unchecked_sub`

```rust
pub const unsafe fn unchecked_sub<T: Copy>(x: T, y: T) -> T
```

`std::intrinsics::unchecked_sub`, also `core::intrinsics::unchecked_sub`. Nightly-only: `core_intrinsics`.

Returns the result of an unchecked subtraction, resulting in
undefined behavior when `x - y > T::MAX` or `x - y < T::MIN`.

The stable counterpart of this intrinsic is `unchecked_sub` on the various
integer types, such as [`u16::unchecked_sub`](../../primitive-types/integer-types/arithmetic/unchecked-sub.md#unchecked_sub) and [`i64::unchecked_sub`](../../primitive-types/integer-types/arithmetic/unchecked-sub.md#unchecked_sub).

## `unchecked_mul`

```rust
pub const unsafe fn unchecked_mul<T: Copy>(x: T, y: T) -> T
```

`std::intrinsics::unchecked_mul`, also `core::intrinsics::unchecked_mul`. Nightly-only: `core_intrinsics`.

Returns the result of an unchecked multiplication, resulting in
undefined behavior when `x * y > T::MAX` or `x * y < T::MIN`.

The stable counterpart of this intrinsic is `unchecked_mul` on the various
integer types, such as [`u16::unchecked_mul`](../../primitive-types/integer-types/arithmetic/strict-mul-and-unchecked-mul.md#unchecked_mul) and [`i64::unchecked_mul`](../../primitive-types/integer-types/arithmetic/strict-mul-and-unchecked-mul.md#unchecked_mul).

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L2101).

# Wrapping arithmetic: `wrapping_add`, `wrapping_sub` and `wrapping_mul`

## `wrapping_add`

```rust
pub const fn wrapping_add<T: Copy>(a: T, b: T) -> T
```

`std::intrinsics::wrapping_add`, also `core::intrinsics::wrapping_add`. Nightly-only: `core_intrinsics`.

Wrapping (modular) addition. Computes `a + b`,
wrapping around at the boundary of the type.

[Safe to call, unlike most intrinsics](../abort-breakpoint-and-catch-unwind.md#abort).

The stabilized versions of this intrinsic are available on the integer
primitives via the `wrapping_add` method. For example,
[`u32::wrapping_add`](../../primitive-types/integer-types/arithmetic/saturating-add-and-wrapping-add.md#wrapping_add)

## `wrapping_sub`

```rust
pub const fn wrapping_sub<T: Copy>(a: T, b: T) -> T
```

`std::intrinsics::wrapping_sub`, also `core::intrinsics::wrapping_sub`. Nightly-only: `core_intrinsics`.

Wrapping (modular) subtraction. Computes `a - b`,
wrapping around at the boundary of the type.

[Safe to call, unlike most intrinsics](../abort-breakpoint-and-catch-unwind.md#abort).

The stabilized versions of this intrinsic are available on the integer
primitives via the `wrapping_sub` method. For example,
[`u32::wrapping_sub`](../../primitive-types/integer-types/arithmetic/saturating-sub-and-wrapping-sub.md#wrapping_sub)

## `wrapping_mul`

```rust
pub const fn wrapping_mul<T: Copy>(a: T, b: T) -> T
```

`std::intrinsics::wrapping_mul`, also `core::intrinsics::wrapping_mul`. Nightly-only: `core_intrinsics`.

Wrapping (modular) multiplication. Computes `a * b`, wrapping around at the boundary of the type.

[Safe to call, unlike most intrinsics](../abort-breakpoint-and-catch-unwind.md#abort).

The stabilized versions of this intrinsic are available on the integer
primitives via the `wrapping_mul` method. For example,
[`u32::wrapping_mul`](../../primitive-types/integer-types/arithmetic/saturating-mul-and-wrapping-mul.md#wrapping_mul)

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L2181).

# Saturating arithmetic: `saturating_add` and `saturating_sub`

## `saturating_add`

```rust
pub const fn saturating_add<T: Copy>(a: T, b: T) -> T
```

`std::intrinsics::saturating_add`, also `core::intrinsics::saturating_add`. Nightly-only: `core_intrinsics`.

Computes `a + b`, saturating at numeric bounds.

[Safe to call, unlike most intrinsics](../abort-breakpoint-and-catch-unwind.md#abort).

The stabilized versions of this intrinsic are available on the integer
primitives via the `saturating_add` method. For example,
[`u32::saturating_add`](../../primitive-types/integer-types/arithmetic/saturating-add-and-wrapping-add.md#saturating_add)

## `saturating_sub`

```rust
pub const fn saturating_sub<T: Copy>(a: T, b: T) -> T
```

`std::intrinsics::saturating_sub`, also `core::intrinsics::saturating_sub`. Nightly-only: `core_intrinsics`.

Computes `a - b`, saturating at numeric bounds.

[Safe to call, unlike most intrinsics](../abort-breakpoint-and-catch-unwind.md#abort).

The stabilized versions of this intrinsic are available on the integer
primitives via the `saturating_sub` method. For example,
[`u32::saturating_sub`](../../primitive-types/integer-types/arithmetic/saturating-sub-and-wrapping-sub.md#saturating_sub)

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L2226).

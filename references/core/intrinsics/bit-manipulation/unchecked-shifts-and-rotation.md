# Shifts and rotation: `unchecked_shl`, `unchecked_shr`, `rotate_left` and `rotate_right`

## `unchecked_shl`

```rust
pub const unsafe fn unchecked_shl<T: Copy, U: Copy>(x: T, y: U) -> T
```

`std::intrinsics::unchecked_shl`, also `core::intrinsics::unchecked_shl`. Nightly-only: `core_intrinsics`.

Performs an unchecked left shift, resulting in undefined behavior when
`y < 0` or `y >= N`, where N is the width of T in bits.

Safe wrappers for this intrinsic are available on the integer
primitives via the `checked_shl` method. For example,
[`u32::checked_shl`](../../primitive-types/integer-types/shifts/checked-shl-and-overflowing-shl.md#checked_shl)

## `unchecked_shr`

```rust
pub const unsafe fn unchecked_shr<T: Copy, U: Copy>(x: T, y: U) -> T
```

`std::intrinsics::unchecked_shr`, also `core::intrinsics::unchecked_shr`. Nightly-only: `core_intrinsics`.

Performs an unchecked right shift, resulting in undefined behavior when
`y < 0` or `y >= N`, where N is the width of T in bits.

Safe wrappers for this intrinsic are available on the integer
primitives via the `checked_shr` method. For example,
[`u32::checked_shr`](../../primitive-types/integer-types/shifts/checked-shr-and-overflowing-shr.md#checked_shr)

## `rotate_left`

```rust
pub const fn rotate_left<T: FunnelShift>(x: T, shift: u32) -> T
```

`std::intrinsics::rotate_left`, also `core::intrinsics::rotate_left`. Nightly-only: `core_intrinsics`.

Performs rotate left.

[Safe to call, unlike most intrinsics](../abort-breakpoint-and-catch-unwind.md#abort).

The stabilized versions of this intrinsic are available on the integer
primitives via the `rotate_left` method. For example,
[`u32::rotate_left`](../../primitive-types/integer-types/bit-operations/rotate-left-and-rotate-right.md#rotate_left)

## `rotate_right`

```rust
pub const fn rotate_right<T: FunnelShift>(x: T, shift: u32) -> T
```

`std::intrinsics::rotate_right`, also `core::intrinsics::rotate_right`. Nightly-only: `core_intrinsics`.

Performs rotate right.

[Safe to call, unlike most intrinsics](../abort-breakpoint-and-catch-unwind.md#abort).

The stabilized versions of this intrinsic are available on the integer
primitives via the `rotate_right` method. For example,
[`u32::rotate_right`](../../primitive-types/integer-types/bit-operations/rotate-left-and-rotate-right.md#rotate_right)

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L2081).

# Combining two values: `unchecked_funnel_shl`, `unchecked_funnel_shr`, `disjoint_bitor` and `carryless_mul`

## `unchecked_funnel_shl`

```rust
pub const unsafe fn unchecked_funnel_shl<T: FunnelShift>(a: T, b: T, shift: u32) -> T
```

`std::intrinsics::unchecked_funnel_shl`, also `core::intrinsics::unchecked_funnel_shl`. Nightly-only: `funnel_shifts`; const is nightly-only: `funnel_shifts`.

Funnel Shift left.

Concatenates `a` and `b` (with `a` in the most significant half),
creating an integer twice as wide. Then shift this integer left
by `shift`), and extract the most significant half. If `a` and `b`
are the same, this is equivalent to a rotate left operation.

It is undefined behavior if `shift` is greater than or equal to the
bit size of `T`.

Safe versions of this intrinsic are available on the integer primitives
via the `funnel_shl` method. For example, [`u32::funnel_shl`](../../primitive-types/integer-types/shifts/funnel-shl-and-unchecked-funnel-shl.md#funnel_shl).

## `unchecked_funnel_shr`

```rust
pub const unsafe fn unchecked_funnel_shr<T: FunnelShift>(a: T, b: T, shift: u32) -> T
```

`std::intrinsics::unchecked_funnel_shr`, also `core::intrinsics::unchecked_funnel_shr`. Nightly-only: `funnel_shifts`; const is nightly-only: `funnel_shifts`.

Funnel Shift right.

Concatenates `a` and `b` (with `a` in the most significant half),
creating an integer twice as wide. Then shift this integer right
by `shift` (taken modulo the bit size of `T`), and extract the
least significant half. If `a` and `b` are the same, this is equivalent
to a rotate right operation.

It is undefined behavior if `shift` is greater than or equal to the
bit size of `T`.

Safer versions of this intrinsic are available on the integer primitives
via the `funnel_shr` method. For example, [`u32::funnel_shr`](../../primitive-types/integer-types/shifts/funnel-shr-and-unchecked-funnel-shr.md#funnel_shr)

## `disjoint_bitor`

```rust
pub const unsafe fn disjoint_bitor<T: DisjointBitOr>(a: T, b: T) -> T
```

`std::intrinsics::disjoint_bitor`, also `core::intrinsics::disjoint_bitor`. Nightly-only: `core_intrinsics`; const is nightly-only: `disjoint_bitor`.

Combine two values which have no bits in common.

This allows the backend to implement it as `a + b` *or* `a | b`,
depending which is easier to implement on a specific target.

### Safety

Requires that `(a & b) == 0`, or equivalently that `(a | b) == (a + b)`.

Otherwise it's immediate UB.

## `carryless_mul`

```rust
pub const fn carryless_mul<T: CarrylessMul>(a: T, b: T) -> T
```

`std::intrinsics::carryless_mul`, also `core::intrinsics::carryless_mul`. Nightly-only: `uint_carryless_mul`; const is nightly-only: `uint_carryless_mul`.

Carryless multiply.

Safe versions of this intrinsic are available on the integer primitives
via the `carryless_mul` method. For example, [`u32::carryless_mul`](../../primitive-types/integer-types/bit-operations/carryless-mul.md).

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L2260).

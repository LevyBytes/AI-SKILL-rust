# `std::intrinsics::fallback` traits: `CarryingMulAdd`, `CarrylessMul`, `DisjointBitOr` and `FunnelShift`

## `CarryingMulAdd` trait

```rust
pub trait CarryingMulAdd: Copy + 'static
```

`std::intrinsics::fallback::CarryingMulAdd`, also `core::intrinsics::fallback::CarryingMulAdd`. Nightly-only: `core_intrinsics_fallbacks`; const is nightly-only: `core_intrinsics_fallbacks`.

### `Unsigned`

```rust
type Unsigned: Copy + 'static
```

Required. Nightly-only: `core_intrinsics_fallbacks`; const is nightly-only: `core_intrinsics_fallbacks`.

### `carrying_mul_add`

```rust
fn carrying_mul_add(
    self,
    multiplicand: Self,
    addend: Self,
    carry: Self,
) -> (Self::Unsigned, Self)
```

Required. Nightly-only: `core_intrinsics_fallbacks`; const is nightly-only: `core_intrinsics_fallbacks`.

## `CarrylessMul` trait

```rust
pub trait CarrylessMul: Copy + 'static
```

`std::intrinsics::fallback::CarrylessMul`, also `core::intrinsics::fallback::CarrylessMul`. Nightly-only: `core_intrinsics_fallbacks`; const is nightly-only: `core_intrinsics_fallbacks`.

### `carryless_mul`

```rust
fn carryless_mul(self, rhs: Self) -> Self
```

Required. Nightly-only: `core_intrinsics_fallbacks`; const is nightly-only: `core_intrinsics_fallbacks`.

See [`super::carryless_mul`](bit-manipulation/funnel-shifts-and-merging.md#carryless_mul); we just need the trait indirection to handle
different types since calling intrinsics with generics doesn't work.

## `DisjointBitOr` trait

```rust
pub trait DisjointBitOr: Copy + 'static
```

`std::intrinsics::fallback::DisjointBitOr`, also `core::intrinsics::fallback::DisjointBitOr`. Nightly-only: `core_intrinsics_fallbacks`; const is nightly-only: `core_intrinsics_fallbacks`.

### `disjoint_bitor`

```rust
unsafe fn disjoint_bitor(self, other: Self) -> Self
```

Required. Nightly-only: `core_intrinsics_fallbacks`; const is nightly-only: `core_intrinsics_fallbacks`.

See [`super::disjoint_bitor`](bit-manipulation/funnel-shifts-and-merging.md#disjoint_bitor); we just need the trait indirection to handle
different types since calling intrinsics with generics doesn't work.

## `FunnelShift` trait

```rust
pub trait FunnelShift: Copy + 'static
```

`std::intrinsics::fallback::FunnelShift`, also `core::intrinsics::fallback::FunnelShift`. Nightly-only: `core_intrinsics_fallbacks`; const is nightly-only: `core_intrinsics_fallbacks`.

### `unchecked_funnel_shl`

```rust
unsafe fn unchecked_funnel_shl(self, right: Self, shift: u32) -> Self
```

Required. Nightly-only: `core_intrinsics_fallbacks`; const is nightly-only: `core_intrinsics_fallbacks`.

See [`super::unchecked_funnel_shl`](bit-manipulation/funnel-shifts-and-merging.md#unchecked_funnel_shl); we just need the trait indirection to handle
different types since calling intrinsics with generics doesn't work.

### `unchecked_funnel_shr`

```rust
unsafe fn unchecked_funnel_shr(self, right: Self, shift: u32) -> Self
```

Required. Nightly-only: `core_intrinsics_fallbacks`; const is nightly-only: `core_intrinsics_fallbacks`.

See [`super::unchecked_funnel_shr`](bit-manipulation/funnel-shifts-and-merging.md#unchecked_funnel_shr); we just need the trait indirection to handle
different types since calling intrinsics with generics doesn't work.

Source: [`fallback.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/fallback.rs#L11).

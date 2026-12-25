# `TypeId` intrinsics for enum variants: `type_id_variants`, `variant_name`, `variant_non_exhaustive` and `non_exhaustive`

## `type_id_variants`

```rust
pub const fn type_id_variants(_id: TypeId) -> usize
```

`std::intrinsics::type_id_variants`, also `core::intrinsics::type_id_variants`. Nightly-only: `core_intrinsics`.

Gets the number of variants of the type represented by this `TypeId`.

The more user-friendly version of this intrinsic is [`core::any::TypeId::variants`](../../any/type-id-struct/variants-and-variant.md#variants).

## `variant_name`

```rust
pub const fn variant_name(_base: TypeId, _variant_index: usize) -> &'static str
```

`std::intrinsics::variant_name`, also `core::intrinsics::variant_name`. Nightly-only: `core_intrinsics`.

Gets the name of the variant represented by the base `TypeId` and variant_idx.

The more user-friendly version of this intrinsic is [`core::mem::type_info::VariantId::name`](../../mem/type-info/variant-id-struct.md#name).

## `variant_non_exhaustive`

```rust
pub const fn variant_non_exhaustive(base: TypeId, variant: usize) -> bool
```

`std::intrinsics::variant_non_exhaustive`, also `core::intrinsics::variant_non_exhaustive`. Nightly-only: `core_intrinsics`.

Returns true when the variant represented by the base `TypeId` and variant_idx is non
exhaustive.

The more user-friendly version of this intrinsic is
[`core::mem::type_info::VariantId::non_exhaustive`](../../mem/type-info/variant-id-struct.md#non_exhaustive).

## `non_exhaustive`

```rust
pub const fn non_exhaustive(_id: TypeId) -> bool
```

`std::intrinsics::non_exhaustive`, also `core::intrinsics::non_exhaustive`. Nightly-only: `core_intrinsics`.

Checks whether this type is non-exhaustive.

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L3091).

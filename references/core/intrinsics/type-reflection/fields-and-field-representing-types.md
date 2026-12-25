# `TypeId` intrinsics for fields: `type_id_fields`, `type_id_field_representing_type` and `field_representing_type_name`

## `type_id_fields`

```rust
pub const fn type_id_fields(_id: TypeId, _variant_index: usize) -> usize
```

`std::intrinsics::type_id_fields`, also `core::intrinsics::type_id_fields`. Nightly-only: `core_intrinsics`.

Gets the number of fields at the given `variant_index` represented by this `TypeId`.

The more user-friendly version of this intrinsic is [`core::any::TypeId::fields`](../../any/type-id-struct/fields.md).

## `type_id_field_representing_type`

```rust
pub const fn type_id_field_representing_type(
    _id: TypeId,
    _variant_index: usize,
    _field_index: usize,
) -> TypeId
```

`std::intrinsics::type_id_field_representing_type`, also `core::intrinsics::type_id_field_representing_type`. Nightly-only: `core_intrinsics`.

Gets the [`FieldRepresentingType`](../../field-module.md)'s `TypeId` at the given index of the type represented by this `TypeId`.

The more user-friendly version of this intrinsic is [`core::any::TypeId::field`](../../any/type-id-struct/field.md).

## `field_representing_type_actual_type_id`

```rust
pub const fn field_representing_type_actual_type_id(_frt_type_id: TypeId) -> TypeId
```

`std::intrinsics::field_representing_type_actual_type_id`, also `core::intrinsics::field_representing_type_actual_type_id`. Nightly-only: `core_intrinsics`.

Gets the actual field `TypeId` of the [`FieldRepresentingType`](../../field-module.md)'s `TypeId`.

The more user-friendly version of this intrinsic is [`core::mem::type_info::FieldId::type_id`](../../mem/type-info/field-id-type-id-name-and-offset.md#type_id).

## `field_representing_type_name`

```rust
pub const fn field_representing_type_name(_frt_type_id: TypeId) -> &'static str
```

`std::intrinsics::field_representing_type_name`, also `core::intrinsics::field_representing_type_name`. Nightly-only: `core_intrinsics`.

Gets the name of the field represented by the [`FieldRepresentingType`](../../field-module.md)'s `TypeId`.

The more user-friendly version of this intrinsic is [`core::mem::type_info::FieldId::name`](../../mem/type-info/field-id-type-id-name-and-offset.md#name).

## `field_representing_type_offset`

```rust
pub const fn field_representing_type_offset(_frt_type_id: TypeId) -> usize
```

`std::intrinsics::field_representing_type_offset`, also `core::intrinsics::field_representing_type_offset`. Nightly-only: `core_intrinsics`.

Gets the name of the field represented by the [`FieldRepresentingType`](../../field-module.md)'s `TypeId`.

The more user-friendly version of this intrinsic is [`core::mem::type_info::FieldId::name`](../../mem/type-info/field-id-type-id-name-and-offset.md#name).

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L3121).

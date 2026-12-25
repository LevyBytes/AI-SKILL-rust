# Intrinsics about one type: `type_name`, `type_id`, `type_id_eq`, `type_of`, `type_id_vtable` and `type_id_generics`

## `type_name`

```rust
pub const fn type_name<T: ?Sized>() -> &'static str
```

`std::intrinsics::type_name`, also `core::intrinsics::type_name`. Nightly-only: `core_intrinsics`.

Gets a static string slice containing the name of a type.

[Can only be called at compile time, unlike most intrinsics](../type-layout/needs-drop-function.md).

The stabilized version of this intrinsic is [`core::any::type_name`](../../any/type-name-and-type-name-of-val.md#type_name).

## `type_id`

```rust
pub const fn type_id<T: ?Sized>() -> TypeId
```

`std::intrinsics::type_id`, also `core::intrinsics::type_id`. Nightly-only: `core_intrinsics`.

Gets an identifier which is globally unique to the specified type. This
function will return the same value for a type regardless of whichever
crate it is invoked in.

[Can only be called at compile time, unlike most intrinsics](../type-layout/needs-drop-function.md).

The stabilized version of this intrinsic is [`core::any::TypeId::of`](../../any/type-id-struct/of.md).

## `type_id_eq`

```rust
pub const fn type_id_eq(a: TypeId, b: TypeId) -> bool
```

`std::intrinsics::type_id_eq`, also `core::intrinsics::type_id_eq`. Nightly-only: `core_intrinsics`.

Tests (at compile-time) if two [`crate::any::TypeId`](../../any/type-id-struct/type-id-struct.md) instances identify the
same type. This is necessary because at const-eval time the actual discriminating
data is opaque and cannot be inspected directly.

The stabilized version of this intrinsic is the [PartialEq](../../cmp/partial-eq-trait/partial-eq-trait.md) impl for [`core::any::TypeId`](../../any/type-id-struct/type-id-struct.md).

## `type_of`

```rust
pub const fn type_of(_id: TypeId) -> Type
```

`std::intrinsics::type_of`, also `core::intrinsics::type_of`. Nightly-only: `core_intrinsics`.

Compute the type information of a concrete type.
It can only be called at compile time, the backends do
not implement it.

## `type_id_vtable`

```rust
pub const fn type_id_vtable(_id: TypeId, _trait: TypeId) -> Option<DynMetadata<*const ()>>
```

`std::intrinsics::type_id_vtable`, also `core::intrinsics::type_id_vtable`. Nightly-only: `core_intrinsics`.

Check if a type represented by a `TypeId` implements a trait represented by a `TypeId`.
It can only be called at compile time, the backends do
not implement it. If it implements the trait the dyn metadata gets returned for vtable access.

## `type_id_generics`

```rust
pub const fn type_id_generics(_id: TypeId) -> &'static [Generic]
```

`std::intrinsics::type_id_generics`, also `core::intrinsics::type_id_generics`. Nightly-only: `core_intrinsics`.

Returns the list of generic args on this type.
Only meaningful for Adts, closures, ... Everything else returns an empty slice.

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L3020).

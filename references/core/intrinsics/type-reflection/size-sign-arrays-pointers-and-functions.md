# `TypeId` intrinsics for simple types: size, sign, array length, element, pointee and function pointer

## `type_id_is_signed`

```rust
pub const fn type_id_is_signed(_id: TypeId) -> bool
```

`std::intrinsics::type_id_is_signed`, also `core::intrinsics::type_id_is_signed`. Nightly-only: `core_intrinsics`.

Returns whether the type represented by this `TypeId` is a signed integer.

The more user-friendly version of this intrinsic is [`core::any::TypeId::is_signed`](../../any/type-id-struct/is-signed.md).

## `size_of_type_id`

```rust
pub const fn size_of_type_id(_id: TypeId) -> Option<usize>
```

`std::intrinsics::size_of_type_id`, also `core::intrinsics::size_of_type_id`. Nightly-only: `core_intrinsics`.

Gets the size of the type represented by this `TypeId`.

The more user-friendly version of this intrinsic is [`core::any::TypeId::size`](../../any/type-id-struct/size.md).

## `type_id_array_len`

```rust
pub const fn type_id_array_len(_id: TypeId) -> usize
```

`std::intrinsics::type_id_array_len`, also `core::intrinsics::type_id_array_len`. Nightly-only: `core_intrinsics`.

Gets the length of the array represented by this `TypeId`.

The more user-friendly version of this intrinsic is [`core::any::TypeId::array_len`](../../any/type-id-struct/element-ty-and-array-len.md#array_len).

## `type_id_element_ty`

```rust
pub const fn type_id_element_ty(_id: TypeId) -> Option<TypeId>
```

`std::intrinsics::type_id_element_ty`, also `core::intrinsics::type_id_element_ty`. Nightly-only: `core_intrinsics`.

Gets the type of each element of the array or slice represented by this `TypeId`.

The more user-friendly version of this intrinsic is [`core::any::TypeId::element_ty`](../../any/type-id-struct/element-ty-and-array-len.md#element_ty).

## `type_id_points_to`

```rust
pub const fn type_id_points_to(_id: TypeId) -> Option<TypeId>
```

`std::intrinsics::type_id_points_to`, also `core::intrinsics::type_id_points_to`. Nightly-only: `core_intrinsics`.

Given a `TypeId` that represents a pointer this returns the `TypeId` which that pointer
points to. When called on anything else this returns None.

The more user-friendly version of this intrinsic is [`core::any::TypeId::points_to`](../../any/type-id-struct/points-to-and-points-mutably.md#points_to).

## `type_id_points_mutably`

```rust
pub const fn type_id_points_mutably(_id: TypeId) -> bool
```

`std::intrinsics::type_id_points_mutably`, also `core::intrinsics::type_id_points_mutably`. Nightly-only: `core_intrinsics`.

Given a `TypeId` that represents a pointer returns whether that pointer is mutable.
When called on anything else this returns `false`.

The more user-friendly version of this intrinsic is [`core::any::TypeId::points_mutably`](../../any/type-id-struct/points-to-and-points-mutably.md#points_mutably).

## `type_id_function_ptr`

```rust
pub const fn type_id_function_ptr(_type_id: TypeId) -> Option<FnPtr>
```

`std::intrinsics::type_id_function_ptr`, also `core::intrinsics::type_id_function_ptr`. Nightly-only: `core_intrinsics`.

Given a `TypeId` that represents a function pointer returns an [`core::mem::type_info::FnPtr`](../../mem/type-info/fn-ptr-struct.md).
When called on something else this returns `None`.

The more user-friendly version of this intrinsic is [`core::any::TypeId::function_ptr`](../../any/type-id-struct/function-ptr.md).

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L3059).

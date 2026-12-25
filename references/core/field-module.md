# `std::field`: `Field`, `field_of` and `FieldRepresentingType`

## `field` module

Module `std::field`, also `core::field`. Nightly-only: `field_projections`.

Field Reflection

## `Field` trait

```rust
pub unsafe trait Field: Send + Sync + Copy
```

`std::field::Field`, also `core::field::Field`. Nightly-only: `field_projections`.

Type representing a field of a `struct`, `union`, `enum` variant or tuple.

### Safety

Given a valid value of type `Self::Base`, there exists a valid value of type `Self::Type` at
byte offset `OFFSET`

### `Base`

```rust
type Base
```

Required. Nightly-only: `field_projections`.

The type of the base where this field exists in.

### `Type`

```rust
type Type
```

Required. Nightly-only: `field_projections`.

The type of the field.

### `OFFSET`

```rust
const OFFSET: usize
```

Provided. Nightly-only: `field_projections`.

The offset of the field in bytes.

## `FieldRepresentingType` struct

```rust
pub struct FieldRepresentingType<T: ?Sized, const VARIANT: u32, const FIELD: u32> { /* private fields */ }
```

`std::field::FieldRepresentingType`, also `core::field::FieldRepresentingType`. Nightly-only: `field_representing_type_raw`.

Field Representing Type

### Trait implementations

```rust
impl<T: ?Sized, const VARIANT: u32, const FIELD: u32> Debug for FieldRepresentingType<T, VARIANT, FIELD>
impl<T: ?Sized, const VARIANT: u32, const FIELD: u32> Copy for FieldRepresentingType<T, VARIANT, FIELD>
impl<T: ?Sized, const VARIANT: u32, const FIELD: u32> Clone for FieldRepresentingType<T, VARIANT, FIELD>
impl<T: ?Sized, const VARIANT: u32, const FIELD: u32> Default for FieldRepresentingType<T, VARIANT, FIELD>
impl<T: ?Sized, const VARIANT: u32, const FIELD: u32> Hash for FieldRepresentingType<T, VARIANT, FIELD>
impl<T: ?Sized, const VARIANT: u32, const FIELD: u32> PartialEq for FieldRepresentingType<T, VARIANT, FIELD>
impl<T: ?Sized, const VARIANT: u32, const FIELD: u32> Eq for FieldRepresentingType<T, VARIANT, FIELD>
impl<T: ?Sized, const VARIANT: u32, const FIELD: u32> PartialOrd for FieldRepresentingType<T, VARIANT, FIELD>
impl<T: ?Sized, const VARIANT: u32, const FIELD: u32> Ord for FieldRepresentingType<T, VARIANT, FIELD>
```

## `field_of!`

```rust
pub macro field_of($Container:ty, $($fields:expr)+ $(,)?) {
    ...
}
```

`std::field::field_of`, also `core::field::field_of`. Nightly-only: `field_projections`.

Expands to the field representing type of the given field.

The container type may be a tuple, `struct`, `union` or `enum`. In the case of an enum, the
variant must also be specified. Only a single field is supported.

Source: [`field.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/field.rs).

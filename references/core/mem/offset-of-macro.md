# `std::mem::offset_of` macro, with examples and unstable extensions

## `std::mem::offset_of` macro

```rust
pub macro offset_of($Container:ty, $($fields:expr)+ $(,)?) {
    ...
}
```

`std::mem::offset_of`, also `core::mem::offset_of`. Stable since 1.77.0.

Expands to the offset in bytes of a field from the beginning of the given type.

The type may be a `struct`, `enum`, `union`, or tuple.

The field may be a nested field (`field1.field2`), but not an array index.
The field must be visible to the call site.

The offset is returned as a [`usize`](../primitive-types/integer-types/unsigned-types.md).

## Examples

```rust
use std::mem;
#[repr(C)]
struct FieldStruct {
    first: u8,
    second: u16,
    third: u8
}

assert_eq!(mem::offset_of!(FieldStruct, first), 0);
assert_eq!(mem::offset_of!(FieldStruct, second), 2);
assert_eq!(mem::offset_of!(FieldStruct, third), 4);

#[repr(C)]
struct NestedA {
    b: NestedB
}

#[repr(C)]
struct NestedB(u8);

assert_eq!(mem::offset_of!(NestedA, b.0), 0);
```

## Unstable features

The following unstable features expand the functionality of `offset_of!`:

* [`offset_of_enum`](../../unstable-features/language-features/types-and-traits/offset-of-enum-feature.md) - allows `enum` variants to be traversed as if they were fields.
* [`offset_of_slice`](../../unstable-features/language-features/types-and-traits/offset-of-slice-feature.md) - allows getting the offset of a field of type `[T]`.

Source: [`mem`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/mod.rs#L1669).

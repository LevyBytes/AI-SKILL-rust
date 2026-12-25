# Field offset intrinsics: `offset_of` and `field_offset`

## `offset_of`

```rust
pub const fn offset_of<T: PointeeSized>(variant: u32, field: u32) -> usize
```

`std::intrinsics::offset_of`, also `core::intrinsics::offset_of`. Nightly-only: `core_intrinsics`.

The offset of a field inside a type.

[Safe to call, unlike most intrinsics](../abort-breakpoint-and-catch-unwind.md#abort).

This intrinsic can only be evaluated at compile-time, and should only appear in
constants or inline const blocks.

The stabilized version of this intrinsic is [`core::mem::offset_of`](../../mem/offset-of-macro.md).
This intrinsic is also a lang item so `offset_of!` can desugar to calls to it.

## `field_offset`

```rust
pub const fn field_offset<F: Field>() -> usize
```

`std::intrinsics::field_offset`, also `core::intrinsics::field_offset`. Nightly-only: `field_projections`.

The offset of a field queried by its field representing type.

Returns the offset of the field represented by `F`. This function essentially does the same as
the [`offset_of`](#offset_of) intrinsic, but expects the field to be represented by a generic rather than
the variant and field indices. This also is a safe intrinsic and can only be evaluated at
compile-time, so it should only appear in constants or inline const blocks.

There should be no need to call this intrinsic manually, as its value is used to define
[`Field::OFFSET`](../../field-module.md#offset), which is publicly accessible.

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L2931).
